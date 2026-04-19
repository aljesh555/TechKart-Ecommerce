# TechKart - E-Commerce Platform with Intelligent Recommendation System

A full-featured Django-based e-commerce web application for tech products, featuring **content-based product recommendations**, secure authentication, cart management, and order processing.

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Django](https://img.shields.io/badge/Django-5.x-green)
![scikit--learn](https://img.shields.io/badge/scikit--learn-ML-orange)

---

## Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Setup & Installation](#setup--installation)
- [Algorithms in Detail](#algorithms-in-detail)
  - [1. Content-Based Recommendation (Heuristic Scoring)](#1-content-based-recommendation-heuristic-scoring)
  - [2. TF-IDF + Cosine Similarity Recommendation Engine](#2-tf-idf--cosine-similarity-recommendation-engine)
  - [3. Search Algorithm (Multi-Field OR Query)](#3-search-algorithm-multi-field-or-query)
  - [4. Cart Management (Upsert Pattern)](#4-cart-management-upsert-pattern)
  - [5. Price Snapshot Algorithm](#5-price-snapshot-algorithm)
  - [6. Authentication & Security](#6-authentication--security)
  - [7. Candidate Pre-Filtering (Dynamic Query Building)](#7-candidate-pre-filtering-dynamic-query-building)
- [Database Models](#database-models)
- [API Endpoints](#api-endpoints)

---

## Features

- **Product Catalog** with categories, tags, search, and filtering
- **Intelligent Recommendations** using content-based filtering (heuristic + ML)
- **Shopping Cart** with add, update quantity, and remove operations
- **Dual Checkout** — cart checkout and "Buy Now" direct purchase
- **Order Management** with status tracking (pending, confirmed, delivered, cancelled)
- **User Authentication** — register, login, logout with role-based access
- **Admin Panel** — custom Django admin for product/order management
- **Responsive UI** with product detail pages and order history

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python 3.12, Django 5.x |
| ML/NLP | scikit-learn (TF-IDF, Cosine Similarity) |
| Database | SQLite (development) |
| Frontend | Django Templates, HTML/CSS |
| Auth | Django built-in auth (PBKDF2 + SHA256) |

---

## Project Structure

```
techkart/
├── manage.py
├── techkart/              # Project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── store/                 # Main application
│   ├── models.py          # 7 data models
│   ├── views.py           # 16 class-based views
│   ├── recommendation.py  # ML recommendation engine
│   ├── urls.py            # URL routing
│   ├── admin.py           # Admin configuration
│   └── templates/store/   # HTML templates
└── requirements.txt
```

---

## Setup & Installation

```bash
# Clone the repository
git clone https://github.com/aljesh555/TechKart-Ecommerce.git
cd TechKart-Ecommerce

# Create virtual environment
python -m venv myenv
source myenv/bin/activate  # Linux/Mac
# myenv\Scripts\activate   # Windows

# Install dependencies
pip install django scikit-learn pillow

# Run migrations
python manage.py migrate

# Seed sample data (if available)
python manage.py seed_products

# Start server
python manage.py runserver
```

---

## Algorithms in Detail

### 1. Content-Based Recommendation (Heuristic Scoring)

**File:** `store/views.py` — `compute_match_score()`

This is the **primary recommendation algorithm** used on product detail pages. It uses a hand-crafted multi-signal scoring system to rank product similarity.

#### How It Works

The algorithm evaluates each candidate product against the currently viewed product across **4 dimensions**, producing a score from **0 to 100**:

```
Total Score = Tag Match (50) + Category Match (20) + Price Proximity (20) + Name Overlap (10)
```

#### Signal Breakdown

| Signal | Max Points | Algorithm | Formula |
|--------|-----------|-----------|---------|
| **Tag Overlap** | 50 pts | Set intersection ratio | `(|tags_source ∩ tags_candidate| / |tags_source|) × 50` |
| **Category Match** | 20 pts | Exact match boolean | `20 if same category, else 0` |
| **Price Proximity** | 20 pts | Linear decay function | `max(0, 20 × (1 - |price_diff| / source_price))` |
| **Name Overlap** | 10 pts | Word intersection (len > 2) | `min(10, |common_words| × 5)` |

#### Algorithm Pseudocode

```
function compute_match_score(source, candidate):
    score = 0
    
    # Step 1: Tag Similarity (Jaccard-like, 50 pts max)
    src_tags  = lowercase_split(source.tags, ',')
    cand_tags = lowercase_split(candidate.tags, ',')
    if src_tags is not empty:
        overlap_ratio = |src_tags ∩ cand_tags| / |src_tags|
        score += overlap_ratio × 50
    
    # Step 2: Category Match (20 pts)
    if source.category == candidate.category:
        score += 20
    
    # Step 3: Price Proximity (Linear Decay, 20 pts max)
    if source.price > 0:
        relative_diff = |source.price - candidate.price| / source.price
        if relative_diff <= 1.0:   # within 100% price range
            score += max(0, 20 × (1 - relative_diff))
    
    # Step 4: Name Word Overlap (10 pts max)
    common_words = words_in_common(source.name, candidate.name, min_length=3)
    score += min(10, |common_words| × 5)
    
    return min(score, 100)
```

#### Example Scoring

For a source product: **"Sony WH-1000XM5 Headphones"** (₹29,999, Category: Audio, Tags: "bluetooth, wireless, noise-cancelling, sony")

| Candidate | Tags Match | Category | Price | Name | **Total** |
|-----------|-----------|----------|-------|------|-----------|
| Sony WH-1000XM4 | 37.5 (3/4) | 20 | 18.3 | 10 | **85** |
| JBL Tune 750 | 25.0 (2/4) | 20 | 16.7 | 0 | **62** |
| Samsung Galaxy S24 | 0 (0/4) | 0 | 6.7 | 0 | **7** |

#### How Products are Selected

1. **Pre-filter**: Build a dynamic OR query matching any tag OR same category
2. **Score**: Run `compute_match_score()` on every candidate
3. **Rank**: Sort by score descending
4. **Select**: Take top 4 products

---

### 2. TF-IDF + Cosine Similarity Recommendation Engine

**File:** `store/recommendation.py` — `get_recommendations()`

An advanced **ML-powered recommendation engine** using Natural Language Processing (NLP) techniques for deeper text analysis.

#### How It Works

Uses **TF-IDF (Term Frequency-Inverse Document Frequency)** vectorization combined with **Cosine Similarity** to measure text similarity across multiple product attributes.

#### Weighted Score Formula

```
Total Score = (Tag_sim × 0.30) + (Name_sim × 0.20) + (Desc_sim × 0.20) 
            + (Spec_sim × 0.20) + (Price_sim × 0.10)
```

| Component | Weight | Algorithm |
|-----------|--------|-----------|
| Tags Similarity | 30% | TF-IDF + Cosine Similarity |
| Name Similarity | 20% | TF-IDF + Cosine Similarity |
| Description Similarity | 20% | TF-IDF + Cosine Similarity |
| Specification Similarity | 20% | Key-Value Pair Intersection |
| Price Similarity | 10% | Min-Max Normalized Proximity |

#### Sub-Algorithm 1: TF-IDF Text Similarity

```
function text_similarity(text_a, text_b):
    # TF-IDF converts text to numerical vectors based on word importance
    # TF  = (word count in document) / (total words in document)
    # IDF = log(total documents / documents containing word)
    
    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform([text_a, text_b])
    
    # Cosine Similarity measures angle between two vectors
    # cos(θ) = (A · B) / (||A|| × ||B||)
    # Range: 0.0 (completely different) to 1.0 (identical)
    
    return cosine_similarity(tfidf_matrix[0], tfidf_matrix[1])
```

**Why TF-IDF over simple word matching?**
- Weights **rare/specific words** higher (e.g., "OLED" matters more than "the")
- Handles **synonyms and context** better than exact matching
- Industry-standard for text similarity in recommendation systems

#### Sub-Algorithm 2: Specification Similarity (Jaccard-like)

```
function spec_similarity(specs_a, specs_b):
    # Normalize all keys and values to lowercase
    a = normalize(specs_a)  # {"ram": "8gb", "storage": "256gb"}
    b = normalize(specs_b)  # {"ram": "8gb", "battery": "5000mah"}
    
    all_keys = keys(a) ∪ keys(b)           # {"ram", "storage", "battery"}
    matches  = count where a[k] == b[k]     # 1 (ram: 8gb)
    
    return matches / |all_keys|              # 1/3 = 0.333
```

#### Sub-Algorithm 3: Price Similarity (Min-Max Normalization)

```
function price_similarity(price_a, price_b, all_prices):
    # Global normalization using entire catalog's price range
    price_range = max(all_prices) - min(all_prices)
    
    if price_range == 0:
        return 1.0  # all products same price
    
    # Linear proximity score
    return 1.0 - (|price_a - price_b| / price_range)
```

**Why global normalization?**
- A ₹1,000 difference means different things for ₹500 vs ₹50,000 products
- Using the full catalog range provides **context-aware** price comparison

#### Complete Pipeline

```
function get_recommendations(product, count=4):
    candidates = all products except current product
    all_prices = prices of all products (for normalization)
    
    for each candidate:
        tag_score   = TF-IDF_similarity(product.tags, candidate.tags)
        name_score  = TF-IDF_similarity(product.name, candidate.name)  
        desc_score  = TF-IDF_similarity(product.description, candidate.description)
        spec_score  = spec_similarity(product.specs, candidate.specs)
        price_score = price_similarity(product.price, candidate.price, all_prices)
        
        total = tag_score×0.30 + name_score×0.20 + desc_score×0.20 
              + spec_score×0.20 + price_score×0.10
        
        scored.append((candidate, total))
    
    sort scored by total descending
    return top `count` products
```

---

### 3. Search Algorithm (Multi-Field OR Query)

**File:** `store/views.py` — `ProductListView`

#### How It Works

Uses Django's `Q` objects to perform **case-insensitive substring search** across multiple fields simultaneously.

```
function search(query):
    results = Product.filter(
        name__icontains(query)        OR
        description__icontains(query) OR
        tags__icontains(query)
    )
    return results
```

#### Algorithm Properties

| Property | Value |
|----------|-------|
| Search Type | Case-insensitive substring matching (`LIKE '%query%'` in SQL) |
| Fields Searched | name, description, tags |
| Combination | OR (matches any field) |
| Ranking | No ranking — returns all matches in DB order |

#### SQL Equivalent

```sql
SELECT * FROM store_product 
WHERE LOWER(name) LIKE LOWER('%query%')
   OR LOWER(description) LIKE LOWER('%query%')
   OR LOWER(tags) LIKE LOWER('%query%');
```

---

### 4. Cart Management (Upsert Pattern)

**File:** `store/views.py` — `AddToCartView`, `UpdateCartView`

#### Add to Cart Algorithm (Atomic Upsert)

```
function add_to_cart(user, product):
    cart = get_or_create Cart for user       # atomic operation
    item, is_new = get_or_create CartItem(cart, product)
    
    if is_new:
        item.quantity = 1   # default
    else:
        item.quantity += 1  # increment existing
        item.save()
```

**Why `get_or_create`?** It's an atomic database operation — prevents race conditions where two concurrent requests could create duplicate cart items.

#### Update Cart Algorithm (Three-Action State Machine)

```
function update_cart(item, action):
    switch action:
        case 'increase':
            item.quantity += 1
            
        case 'decrease':
            if item.quantity > 1:
                item.quantity -= 1
            else:
                DELETE item    # auto-remove at zero
                
        case 'remove':
            DELETE item        # immediate removal
```

#### Cart Total Calculation

```
Cart.total = Σ (item.product.price × item.quantity) for all items in cart
```

Computed in Python via generator expression — recalculated on every request (no cached/stale totals).

---

### 5. Price Snapshot Algorithm

**File:** `store/views.py` — `CheckoutView`

A critical e-commerce integrity pattern that **freezes prices at the moment of purchase**.

```
function checkout(cart, shipping_info):
    order = create Order(total = cart.get_total())
    
    for each item in cart:
        create OrderItem(
            product  = item.product,
            quantity = item.quantity,
            price    = item.product.price    # SNAPSHOT: frozen at purchase time
        )
    
    clear cart
    return order
```

**Why Price Snapshots Matter:**
- Product prices can change after purchase
- Without snapshots, historical order totals would change retroactively
- Ensures **financial integrity** — what customer paid is permanently recorded
- Industry standard for all e-commerce systems

---

### 6. Authentication & Security

**File:** `store/views.py` — `RegisterView`, `LoginView`

#### Registration Algorithm

```
function register(username, email, password):
    if User.exists(username):
        return error("Username already taken")
    
    user = User.create(
        username = username,
        email    = email,
        password = PBKDF2_SHA256(password)   # Django auto-hashes
    )
    redirect to login
```

#### Login Algorithm with Role-Based Access

```
function login(username, password):
    user = authenticate(username, password)
    # Django internally: hash(input_password) == stored_hash
    
    if user is None:
        return error("Invalid credentials")
        # Note: same message for wrong username OR password (security best practice)
    
    if user.is_staff:
        return error("Admins must use admin panel")
        # Staff are blocked from customer-facing login
    
    create session(user)
    redirect to home
```

#### Security Features

| Feature | Implementation |
|---------|---------------|
| Password Hashing | PBKDF2 + SHA256 (Django default) |
| Password Validation | 4 validators (similarity, length, common, numeric) |
| Session Management | Django sessions with secure cookies |
| Access Control | `@login_required` decorator on all protected views |
| Role Separation | Staff users blocked from customer login |
| Error Messages | Generic "Invalid credentials" (prevents user enumeration) |
| Cart Isolation | `cart__user=request.user` filter prevents cross-user access |

---

### 7. Candidate Pre-Filtering (Dynamic Query Building)

**File:** `store/views.py` — `ProductDetailView`

Before running the scoring algorithm, candidates are pre-filtered to reduce the search space.

```
function get_candidates(product):
    # Parse product tags
    tags = split_and_lowercase(product.tags)
    
    # Build dynamic OR query for each tag
    tag_query = empty
    for each tag in tags:
        tag_query = tag_query OR tags__icontains(tag)
    
    # Combine: same category OR any matching tag
    candidates = Product.filter(
        category == product.category  OR  tag_query
    ).exclude(product.id).distinct()
    
    return candidates
```

**Why Pre-filter?**
- Avoids scoring every product in the database (O(n) → O(k) where k << n)
- `distinct()` prevents duplicate results when a product matches multiple tags
- Ensures recommendations are at least category-relevant or tag-relevant

---

## Database Models

### Entity Relationship Diagram

```
┌──────────┐     ┌──────────────┐     ┌───────────┐
│ Category │────<│   Product    │     │   User    │
│──────────│     │──────────────│     │───────────│
│ id       │     │ id           │     │ id        │
│ name     │     │ name         │     │ username  │
│ desc     │     │ price        │     │ email     │
│ image    │     │ image        │     │ password  │
└──────────┘     │ category_fk  │     └─────┬─────┘
                 │ description  │           │
                 │ tags         │     ┌─────┴─────┐
                 │ created_at   │     │           │
                 └──────────────┘   1:1         1:N
                                      │           │
                                ┌─────┴───┐  ┌────┴─────┐
                                │  Cart   │  │  Order   │
                                │─────────│  │──────────│
                                │ id      │  │ id       │
                                │ user_fk │  │ user_fk  │
                                └────┬────┘  │ full_name│
                                     │       │ phone    │
                                   1:N       │ address  │
                                     │       │ status   │
                                ┌────┴─────┐ │ total    │
                                │ CartItem │ └────┬─────┘
                                │──────────│      │
                                │ id       │    1:N
                                │ cart_fk  │      │
                                │product_fk│ ┌────┴──────┐
                                │ quantity │ │ OrderItem │
                                └──────────┘ │───────────│
                                             │ id        │
                                             │ order_fk  │
                                             │product_fk │
                                             │ quantity   │
                                             │ price     │
                                             └───────────┘
```

---

## API Endpoints

| Method | URL | View | Auth | Description |
|--------|-----|------|------|-------------|
| GET | `/` | HomeView | No | Home page (6 categories, 8 latest products) |
| GET | `/categories/` | CategoryListView | No | All categories |
| GET | `/category/<id>/` | CategoryProductsView | No | Products in category |
| GET | `/products/` | ProductListView | No | All products + search |
| GET | `/product/<id>/` | ProductDetailView | No | Product detail + recommendations |
| GET | `/add-to-cart/<id>/` | AddToCartView | Yes | Add product to cart |
| GET | `/cart/` | ViewCartView | Yes | View cart |
| POST | `/update-cart/<id>/` | UpdateCartView | Yes | Update cart item quantity |
| POST | `/remove-from-cart/<id>/` | RemoveFromCartView | Yes | Remove item from cart |
| GET/POST | `/checkout/` | CheckoutView | Yes | Cart checkout |
| GET/POST | `/buy-now/<id>/` | BuyNowCheckoutView | Yes | Direct purchase |
| GET | `/order-success/<id>/` | OrderSuccessView | Yes | Order confirmation |
| GET | `/orders/` | OrderHistoryView | Yes | Order history |
| GET/POST | `/register/` | RegisterView | No | User registration |
| GET/POST | `/login/` | LoginView | No | User login |
| GET | `/logout/` | LogoutView | No | User logout |

---

## License

This project is developed as part of an academic project (BCA 6th Semester).

---

## Author

- **Aljesh Raut** — [@aljesh555](https://github.com/aljesh555)

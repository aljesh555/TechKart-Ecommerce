# TechKart E-Commerce Project - Complete Sequence Diagrams & Flow Guide

## Project Overview
**TechKart** is a Django-based e-commerce platform for tech products with features including:
- User authentication (Register/Login/Logout)
- Product catalog with categories
- Content-based product recommendations
- Shopping cart management
- Order checkout (cart-based & direct buy)
- Order history tracking

---

## Architecture Components

### 1. **Database Models**
```
User (Django Built-in) ──┬─→ Cart (1:1 relation)
                         ├─→ Order (1:Many)
                         └─→ Review (potential)

Category (1:Many)─→ Product
                        │
                        ├─→ CartItem
                        └─→ OrderItem

Cart (1:Many)─→ CartItem ──→ Product
Order (1:Many)─→ OrderItem ──→ Product
```

### 2. **Views/Controllers**
| Feature | View | HTTP Method | Auth Required |
|---------|------|-------------|---------------|
| Home | `HomeView` | GET | No |
| Category List | `CategoryListView` | GET | No |
| Category Products | `CategoryProductsView` | GET | No |
| Product List (with search) | `ProductListView` | GET | No |
| Product Details | `ProductDetailView` | GET | No |
| Add to Cart | `AddToCartView` | GET | **Yes** |
| View Cart | `ViewCartView` | GET | **Yes** |
| Update Cart | `UpdateCartView` | POST | **Yes** |
| Remove from Cart | `RemoveFromCartView` | POST | **Yes** |
| Checkout (Cart) | `CheckoutView` | GET/POST | **Yes** |
| Buy Now (Direct) | `BuyNowCheckoutView` | GET/POST | **Yes** |
| Order Success | `OrderSuccessView` | GET | **Yes** |
| Order History | `OrderHistoryView` | GET | **Yes** |
| Register | `RegisterView` | GET/POST | No |
| Login | `LoginView` | GET/POST | No |
| Logout | `LogoutView` | GET | No/Optional |

---

## Key Features & Their Flows

### **Feature 1: User Registration**

#### Sequence Diagram - User Registration
```
User          Browser         Django App      Database
│               │                  │               │
├──POST Username/Password──────────>│               │
│               │                  │               │
│               │        ◆ Validate username exists│
│               │        └─────────────────────────>│
│               │<────────Result (Exists/Not Exists)
│               │        ◆ If exists: Show error   │
│               │          If not: Create user     │
│               │                  │               │
│               │<───Redirect to login────────────  │
└───────────────────────────────────────────────────┘
```

**Process Steps:**
1. User fills registration form with username, email, password
2. Form submits to `/register/` (POST)
3. Django checks if username already exists in database
4. If exists: Show error message, re-render form
5. If not exists: Create new User with `User.objects.create_user()`
6. Redirect to login page

**Code Location:** [store/views.py](store/views.py#L366-L390) - `RegisterView`

---

### **Feature 2: User Login & Session Management**

#### Sequence Diagram - User Login
```
User          Browser         Django App      Database
│               │                  │               │
├──POST Username/Password──────────>│               │
│               │                  │               │
│               │    ◆ Authenticate user credentials
│               │    └─────────────────────────────>│
│               │<────Result (Valid/Invalid/Staff)──
│               │                  │               │
│               │        ◆ If Staff: Show error    │
│               │          If Invalid: Show error  │
│               │          If Valid: Create session
│               │                  │               │
│               │<───Session Cookie + Redirect────  │
│               │         to home                   │
└───────────────────────────────────────────────────┘
```

**Process Steps:**
1. User submits credentials to `/login/` (POST)
2. `authenticate()` validates username & password
3. Check if user is staff/admin → block from user panel
4. If validation passes → `login()` creates session
5. Redirect to home page with authenticated session
6. Browser stores session cookie

**Code Location:** [store/views.py](store/views.py#L401-L424) - `LoginView`

---

### **Feature 3: Home Page with Categories & Products**

#### Sequence Diagram - Home Page Load
```
User          Browser         Django App      Database
│               │                  │               │
├──GET /────────────────────────────>│               │
│               │                  │               │
│               │    ◆ Check if user authenticated  │
│               │    ◆ Get cart count (if auth)    │
│               │    ◆ Query 6 categories          │
│               │    └──────────────────────────────>│
│               │<─────Category objects─────────────
│               │    ◆ Query 8 latest products    │
│               │    └──────────────────────────────>│
│               │<─────Product objects──────────────
│               │                  │               │
│               │<─Render home.html with data─────
│               │  (categories, products, cart_count)
└───────────────────────────────────────────────────┘
```

**Process Steps:**
1. User requests `/` (home)
2. `HomeView.get()` executes
3. Fetch 6 categories: `Category.objects.all()[:6]`
4. Fetch 8 latest products: `Product.objects.order_by('-created_at')[:8]`
5. If authenticated user: Get cart count for badge display
6. Render template with data

**Context Data:**
- `categories` - List of 6 Category objects
- `products` - List of 8 Product objects (newest first)
- `cart_count` - Integer (0 if not authenticated)

**Code Location:** [store/views.py](store/views.py#L55-L70) - `HomeView`

---

### **Feature 4: Product Browsing & Search**

#### Sequence Diagram - Product List with Search
```
User          Browser         Django App      Database
│               │                  │               │
├──GET /products/?q=search─────────>│               │
│               │                  │               │
│               │    ◆ Extract search query from URL
│               │    ◆ Query products matching:    │
│               │      - Name (icontains)         │
│               │      - Description (icontains) │
│               │      - Tags (icontains)         │
│               │    └──────────────────────────────>│
│               │<─────Filtered Product objects────
│               │                  │               │
│               │<─Render product_list.html─────
│               │  (products, query, cart_count)
└───────────────────────────────────────────────────┘
```

**Search Logic:**
```python
products = Product.objects.filter(
    Q(name__icontains=q) |           # Search in name
    Q(description__icontains=q) |    # Search in description
    Q(tags__icontains=q)             # Search in tags
)
```

**Query Parameters:**
- `?q=keyword` - Search for products

**Code Location:** [store/views.py](store/views.py#L105-L122) - `ProductListView`

---

### **Feature 5: Product Details with Content-Based Recommendations**

#### Sequence Diagram - Product Detail & Recommendations
```
User          Browser         Django App      Database
│               │                  │               │
├──GET /product/5/─────────────────>│               │
│               │                  │               │
│               │    ◆ Get Product #5              │
│               │    └──────────────────────────────>│
│               │<─────Product object (with tags)──
│               │                  │               │
│               │    ◆ Extract tags & category     │
│               │    ◆ Query candidates:           │
│               │      - Products in same category │
│               │      - Products with matching tags│
│               │    └──────────────────────────────>│
│               │<─────Candidate products──────────
│               │                  │               │
│               │    ◆ Score each candidate:       │
│               │      compute_match_score()       │
│               │      - Tag matching (50 pts max) │
│               │      - Category match (20 pts)   │
│               │      - Price proximity (20 pts)  │
│               │      - Name overlap (10 pts)     │
│               │                  │               │
│               │    ◆ Sort by score, take top 4   │
│               │                  │               │
│               │<─Render product_detail.html──
│               │  (product, tags, recommendations)
└───────────────────────────────────────────────────┘
```

**Scoring Algorithm:**
```
compute_match_score(source_product, candidate_product):
  score = 0
  
  # Tag Matching (50 points max)
  common_tags = source_tags ∩ candidate_tags
  tag_score = (common_tags_count / source_tags_count) × 50
  
  # Category Match (20 points)
  if source.category == candidate.category:
    category_score = 20
  
  # Price Proximity (20 points max)
  price_diff = |source.price - candidate.price| / source.price
  if price_diff ≤ 1.0:
    price_score = 20 × (1 - price_diff)
  
  # Name Overlap (10 points max)
  common_words = source_words ∩ candidate_words (len > 2)
  name_score = min(10, len(common_words) × 5)
  
  total = tag_score + category_score + price_score + name_score
  return min(total, 100)
```

**Example:**
- Source: "Wireless Bluetooth Headphones" in category "Audio" priced $50
- Candidate 1: "Bluetooth Earbuds" in category "Audio" priced $45
  - Tags: "wireless,bluetooth" match → 50 pts
  - Category: Same → 20 pts
  - Price: $5 diff = 10% → 18 pts
  - Name: "Bluetooth" match → 5 pts
  - **Total: 93 pts** ✓ High priority

**Code Location:** [store/views.py](store/views.py#L23-L49) - `compute_match_score()` function
[store/views.py](store/views.py#L125-L158) - `ProductDetailView`

---

### **Feature 6: Add Product to Cart**

#### Sequence Diagram - Add to Cart
```
User          Browser         Django App      Database
│               │                  │               │
├─GET /cart/add/5/─────────────────>│               │
│               │                  │               │
│               ◆ Authentication check
│               │    ├─Not logged in? Redirect to login
│               │
│               │    ◆ If logged in:               │
│               │    ◆ Get or Create Cart for user│
│               │    └──────────────────────────────>│
│               │<────Cart object (user's cart)────
│               │                  │               │
│               │    ◆ Get Product #5             │
│               │    └──────────────────────────────>│
│               │<─────Product object────────────────
│               │                  │               │
│               │    ◆ Get or Create CartItem     │
│               │      (cart, product)            │
│               │    └──────────────────────────────>│
│               │                  │               │
│               │    ◆ If CartItem exists:        │
│               │      Increment quantity + 1     │
│               │    └──────────────────────────────>│
│               │                  │               │
│               │    ◆ Show success message       │
│               │<─Redirect to product detail────
└───────────────────────────────────────────────────┘
```

**Process Logic:**
```python
1. Check if user is authenticated (@login_required)
2. Get or create Cart for user (1:1 relationship)
3. Get Product by ID
4. Get or Create CartItem with (cart, product)
   - If created: quantity = 1
   - If exists: quantity += 1 (save)
5. Show success message
6. Redirect back to product page
```

**Possible Flows:**
- **First time adding**: CartItem created with qty=1
- **Add again same item**: qty incremented (e.g., 1 → 2)
- **Not authenticated**: Redirect to login

**Code Location:** [store/views.py](store/views.py#L163-L179) - `AddToCartView`

---

### **Feature 7: View & Manage Cart**

#### Sequence Diagram - View Cart
```
User          Browser         Django App      Database
│               │                  │               │
├─GET /cart/────────────────────────>│               │
│               │                  │               │
│               ◆ Authentication check
│               │    ├─Not logged in? Redirect to login
│               │
│               │    ◆ Get or Create Cart for user│
│               │    └──────────────────────────────>│
│               │<────Cart object with items─────
│               │                  │               │
│               │    ◆ Calculate cart totals:     │
│               │      - Each CartItem subtotal:  │
│               │        price × quantity         │
│               │      - Grand total: sum all items
│               │      - Item count               │
│               │<─Render cart.html──────────────
│               │  (cart items, totals, buttons)
└───────────────────────────────────────────────────┘
```

#### Sequence Diagram - Update Cart Item Quantity
```
User          Browser         Django App      Database
│               │                  │               │
├─POST /cart/update/3/──────────────>│               │
│  action=increase                   │               │
│               │                  │               │
│               │    ◆ Get CartItem #3            │
│               │    └──────────────────────────────>│
│               │<────CartItem object────────────────
│               │                  │               │
│               │    ◆ Process action:            │
│               │      - increase: qty += 1       │
│               │      - decrease: qty -= 1 (or delete if qty=1)
│               │      - remove: delete CartItem   │
│               │    └──────────────────────────────>│
│               │                  │               │
│               │<─Redirect to /cart/────────────
│               │  (show updated cart)
└───────────────────────────────────────────────────┘
```

**Cart Calculation Methods:**
```python
Cart.get_total():
  return sum(item.get_subtotal() for item in items)
  # Each item: product.price × quantity

Cart.get_item_count():
  return sum(item.quantity for item in items)
  # Total number of products (counting quantities)
```

**Update Actions:**
| Action | Effect |
|--------|--------|
| `increase` | quantity + 1 |
| `decrease` | quantity - 1 (delete if drops to 0) |
| `remove` | Delete CartItem immediately |

**Code Location:**
- View: [store/views.py](store/views.py#L182-L191) - `ViewCartView`
- Update: [store/views.py](store/views.py#L194-L214) - `UpdateCartView`
- Remove: [store/views.py](store/views.py#L217-L227) - `RemoveFromCartView`

---

### **Feature 8: Checkout from Cart**

#### Sequence Diagram - Checkout Flow (Cart → Order)
```
User          Browser         Django App      Database
│               │                  │               │
├─GET /checkout/───────────────────>│               │
│               │                  │               │
│               ◆ Authentication check
│               │
│               │    ◆ Get user's cart           │
│               │    └──────────────────────────────>│
│               │<────Cart with items──────────────
│               │                  │               │
│               │    ◆ Check cart not empty      │
│               │      If empty: error, redirect
│               │                  │               │
│               │<─Render checkout.html─────────
│               │  (cart items, totals, form)
│               │
│               │               [User fills form]
│               │
├─POST /checkout/──────────────────>│               │
│  full_name, phone, address         │               │
│               │                  │               │
│               │    ◆ Validate form fields      │
│               │      (all required)            │
│               │                  │               │
│               │    ◆ Create Order record:      │
│               │      - user, full_name, phone  │
│               │      - address, total, created_at
│               │    └──────────────────────────────>│
│               │<────Order #42 created─────────────
│               │                  │               │
│               │    ◆ For each CartItem:        │
│               │      Create OrderItem:         │
│               │      - order, product         │
│               │      - quantity, price (snapshot)
│               │    └──────────────────────────────>│
│               │<────OrderItems created────────────
│               │                  │               │
│               │    ◆ Clear cart items         │
│               │    └──────────────────────────────>│
│               │                  │               │
│               │<─Redirect to order success────
│               │  (/order/success/42/)
└───────────────────────────────────────────────────┘
```

**Validation Logic:**
```python
Fields Required: full_name, phone, address
If any missing: 
  Re-render form with error message
  Do NOT create order
```

**Order Creation Process:**
```python
1. Validate all fields present
2. Create Order with:
   - user = current user
   - full_name, phone, address (from form)
   - total = cart.get_total()
   - created_at = now
   - status = 'pending'

3. For each CartItem in cart:
   Create OrderItem with:
   - order = newly created order
   - product = cartitem.product
   - quantity = cartitem.quantity
   - price = product.price (snapshot at purchase time)

4. Delete all CartItems (clear cart)
5. Redirect to order success page
```

**Why Price Snapshot?**
- Stores product price at time of purchase
- Protects against future price changes
- Accurate order history

**Code Location:** [store/views.py](store/views.py#L230-T286) - `CheckoutView`

---

### **Feature 9: Buy Now (Direct Checkout)**

#### Sequence Diagram - Buy Now Single Product
```
User          Browser         Django App      Database
│               │                  │               │
├─GET /buy/5/──────────────────────>│               │
│               │                  │               │
│               ◆ Authentication check
│               │
│               │    ◆ Get Product #5            │
│               │    └──────────────────────────────>│
│               │<────Product object────────────────
│               │                  │               │
│               │<─Render checkout_single.html───
│               │  (product with quick form)
│               │
│               │               [User fills form]
│               │
├─POST /buy/5/─────────────────────>│               │
│  full_name, phone, address         │               │
│               │                  │               │
│               │    ◆ Validate form fields      │
│               │      (all required)            │
│               │                  │               │
│               │    ◆ Create Order record:      │
│               │      - user, full_name, phone  │
│               │      - address, total=product.price
│               │    └──────────────────────────────>│
│               │<────Order #43 created─────────────
│               │                  │               │
│               │    ◆ Create single OrderItem:  │
│               │      - order, product         │
│               │      - quantity=1, price      │
│               │    └──────────────────────────────>│
│               │<────OrderItem created─────────────
│               │                  │               │
│               │<─Redirect to order success────
│               │  (/order/success/43/)
└───────────────────────────────────────────────────┘
```

**Key Differences from Cart Checkout:**
| Aspect | Cart Checkout | Buy Now |
|--------|---------------|---------|
| Cart required | ✓ Yes | ✗ No (skipped) |
| Product selection | Multiple | Single |
| Order creation | From cart items | Direct product |
| Template | `checkout.html` | `checkout_single.html` |
| URL | `/checkout/` | `/buy/<product_id>/` |
| CartItems affected | Cleared | Not affected |

**Code Location:** [store/views.py](store/views.py#L289-T329) - `BuyNowCheckoutView`

---

### **Feature 10: Order Success & History**

#### Sequence Diagram - Order Success Page
```
User          Browser         Django App      Database
│               │                  │               │
├─GET /order/success/42/────────────>│               │
│               │                  │               │
│               │    ◆ Get Order #42 (user match)│
│               │    └──────────────────────────────>│
│               │<────Order with items──────────────
│               │                  │               │
│               │<─Render order_success.html────
│               │  (order details, items, total)
└───────────────────────────────────────────────────┘
```

#### Sequence Diagram - Order History
```
User          Browser         Django App      Database
│               │                  │               │
├─GET /orders/──────────────────────>│               │
│               │                  │               │
│               │    ◆ Get all orders for user   │
│               │      Ordered by created_at DESC│
│               │    └──────────────────────────────>│
│               │<────List of orders────────────────
│               │                  │               │
│               │<─Render order_history.html─────
│               │  (list of all past orders)
└───────────────────────────────────────────────────┘
```

**Order Status Values:**
```python
STATUS_CHOICES = [
    ('pending',    'Pending'),
    ('confirmed',  'Confirmed'),
    ('delivered',  'Delivered'),
    ('cancelled',  'Cancelled'),
]
```

**Code Location:**
- Order Success: [store/views.py](store/views.py#L332-L339) - `OrderSuccessView`
- Order History: [store/views.py](store/views.py#L342-L350) - `OrderHistoryView`

---

### **Feature 11: Category Browsing**

#### Sequence Diagram - Category List
```
User          Browser         Django App      Database
│               │                  │               │
├─GET /categories/─────────────────>│               │
│               │                  │               │
│               │    ◆ Query all categories      │
│               │    └──────────────────────────────>│
│               │<────All Category objects───────────
│               │                  │               │
│               │<─Render category_list.html───
│               │  (all categories with images)
└───────────────────────────────────────────────────┘
```

#### Sequence Diagram - Category Products
```
User          Browser         Django App      Database
│               │                  │               │
├─GET /category/3/─────────────────>│               │
│               │                  │               │
│               │    ◆ Get Category #3           │
│               │    └──────────────────────────────>│
│               │<────Category object───────────────
│               │                  │               │
│               │    ◆ Get all products in cat   │
│               │    └──────────────────────────────>│
│               │<────Product objects───────────────
│               │                  │               │
│               │<─Render category_products.html─
│               │  (category info + products)
└───────────────────────────────────────────────────┘
```

**Code Location:**
- Category List: [store/views.py](store/views.py#L76-L87) - `CategoryListView`
- Category Products: [store/views.py](store/views.py#L90-L103) - `CategoryProductsView`

---

## Complete User Journey Map

### **New User Complete Flow**
```
1. Browse Home Page (no auth needed)
   └─ View 6 categories + 8 latest products

2. Register Account
   └─ /register/: Enter username, email, password
   └─ Redirect to login

3. Login
   └─ /login/: Enter credentials
   └─ Create session, redirect to home

4. Explore Products
   └─ Browse categories: /categories/
   └─ View category products: /category/<id>/
   └─ Search products: /products/?q=keyword
   └─ View product details: /product/<id>/
      └─ See 4 recommended products (content-based)

5. Add to Cart
   └─ Click "Add to Cart" on product page
   └─ Redirected back to product (with success message)
   └─ Repeat for more products

6. Review Cart
   └─ /cart/: See all items, quantities, totals
   └─ Update quantities: increase/decrease
   └─ Remove items
   └─ View total price

7. Checkout
   └─ /checkout/: Enter shipping details
   └─ Review order summary
   └─ Submit order
   └─ Redirect to order success page

8. View Order History
   └─ /orders/: See all past orders
   └─ Click order: See order details & items

9. Logout
   └─ /logout/: End session
   └─ Redirect to home
```

### **Alternative: Buy Now Flow**
```
After step 4 (Explore Products):
   └─ Click "Buy Now" on product detail
   └─ /buy/<id>/: Enter shipping details (single product)
   └─ Submit order
   └─ Redirect to order success page
   └─ Cart unaffected (no cart items used)
```

---

## API Endpoints Reference

### **Authentication**
| Method | URL | Purpose | Auth |
|--------|-----|---------|------|
| GET | `/register/` | Show register form | No |
| POST | `/register/` | Create new user | No |
| GET | `/login/` | Show login form | No |
| POST | `/login/` | Authenticate user | No |
| GET | `/logout/` | Logout user | Optional |

### **Browsing**
| Method | URL | Purpose | Auth |
|--------|-----|---------|------|
| GET | `/` | Home page | No |
| GET | `/categories/` | All categories | No |
| GET | `/category/<int:id>/` | Category products | No |
| GET | `/products/` | All products + search | No |
| GET | `/product/<int:id>/` | Product details + recommendations | No |

### **Shopping**
| Method | URL | Purpose | Auth |
|--------|-----|---------|------|
| GET | `/cart/` | View cart | **Yes** |
| GET | `/cart/add/<int:product_id>/` | Add to cart | **Yes** |
| POST | `/cart/update/<int:item_id>/` | Update item qty | **Yes** |
| POST | `/cart/remove/<int:item_id>/` | Remove from cart | **Yes** |

### **Checkout & Orders**
| Method | URL | Purpose | Auth |
|--------|-----|---------|------|
| GET | `/checkout/` | Show checkout form | **Yes** |
| POST | `/checkout/` | Create order from cart | **Yes** |
| GET | `/buy/<int:product_id>/` | Show buy now form | **Yes** |
| POST | `/buy/<int:product_id>/` | Create order (direct) | **Yes** |
| GET | `/order/success/<int:order_id>/` | Order confirmation | **Yes** |
| GET | `/orders/` | Order history | **Yes** |

---

## Database Query Reference

### **Cart Operations**
```python
# Get user's cart
cart = Cart.objects.get(user=user)
# OR create if not exists
cart, created = Cart.objects.get_or_create(user=user)

# Get all items in cart
items = cart.items.all()

# Get cart total
total = cart.get_total()  # Sum of all subtotals

# Get item count
count = cart.get_item_count()  # Sum of quantities
```

### **Order Operations**
```python
# Get user's orders (newest first)
orders = Order.objects.filter(user=user).order_by('-created_at')

# Get specific order with items
order = Order.objects.get(id=42)
items = order.items.all()
```

### **Product Queries**
```python
# Search products
products = Product.objects.filter(
    Q(name__icontains=query) |
    Q(description__icontains=query) |
    Q(tags__icontains=query)
)

# Get products in category
products = Product.objects.filter(category=category)

# Get all products sorted by newest
products = Product.objects.order_by('-created_at')

# Get latest 8 products
products = Product.objects.order_by('-created_at')[:8]
```

---

## Security & Authentication

### **Protected Views (Login Required)**
These views use `@login_required` decorator:
- `AddToCartView`
- `ViewCartView`
- `UpdateCartView`
- `RemoveFromCartView`
- `CheckoutView`
- `BuyNowCheckoutView`
- `OrderSuccessView`
- `OrderHistoryView`

### **Public Views (No Auth)**
Accessible to all users:
- `HomeView`
- `CategoryListView`
- `CategoryProductsView`
- `ProductListView`
- `ProductDetailView`
- `RegisterView`
- `LoginView`

### **Admin Access**
- Django admin panel at `/admin/`
- Only staff users can access
- Regular users blocked from admin

---

## Performance Considerations

### **Query Optimization**
1. **Product Queries**: Use `select_related()` for foreign keys
2. **Cart Display**: Avoid N+1 queries when listing items
3. **Recommendations**: Cache computed scores for high-traffic products

### **Caching Opportunities**
- Category list (static mostly)
- Product tags for recommendation filtering
- Top recommended products

---

## File Structure & Locations

```
techkart/
├── store/
│   ├── models.py              ← Database schemas
│   ├── views.py               ← All view classes
│   ├── urls.py                ← URL routing
│   ├── recommendation.py       ← Recommendation engine
│   ├── templates/store/
│   │   ├── home.html          ← Home page
│   │   ├── category_list.html ← All categories
│   │   ├── category_products.html ← Category products
│   │   ├── product_list.html  ← Product search/list
│   │   ├── product_detail.html ← Product with recommendations
│   │   ├── cart.html          ← View cart
│   │   ├── checkout.html      ← Cart checkout
│   │   ├── checkout_single.html ← Buy now checkout
│   │   ├── order_success.html ← Order confirmation
│   │   ├── order_history.html ← Past orders
│   │   ├── login.html         ← Login form
│   │   └── register.html      ← Registration form
│   └── migrations/            ← Database migrations
├── techkart/
│   ├── settings.py            ← Django settings
│   ├── urls.py                ← Main URL config
│   └── wsgi.py                ← WSGI config
├── manage.py                  ← Django CLI
└── db.sqlite3                 ← Database file
```

---

## Summary Table: All User Actions & Flows

| # | Action | URL | Method | Auth | Creates | Modifies | Deletes |
|---|--------|-----|--------|------|---------|----------|---------|
| 1 | Register | `/register/` | POST | No | User | - | - |
| 2 | Login | `/login/` | POST | No | Session | - | - |
| 3 | View Home | `/` | GET | No | - | - | - |
| 4 | Browse Categories | `/categories/` | GET | No | - | - | - |
| 5 | View Category | `/category/<id>/` | GET | No | - | - | - |
| 6 | Search Products | `/products/` | GET | No | - | - | - |
| 7 | Product Details | `/product/<id>/` | GET | No | - | - | - |
| 8 | Add to Cart | `/cart/add/<id>/` | GET | ✓ | CartItem | - | - |
| 9 | View Cart | `/cart/` | GET | ✓ | - | - | - |
| 10 | Update Cart | `/cart/update/<id>/` | POST | ✓ | - | CartItem | CartItem |
| 11 | Checkout Cart | `/checkout/` | POST | ✓ | Order, OrderItems | - | CartItems |
| 12 | Buy Now | `/buy/<id>/` | POST | ✓ | Order, OrderItem | - | - |
| 13 | Order Success | `/order/success/<id>/` | GET | ✓ | - | - | - |
| 14 | Order History | `/orders/` | GET | ✓ | - | - | - |
| 15 | Logout | `/logout/` | GET | ✓ | - | - | Session |

---

## Next Steps for Creating Visual Diagrams

1. **Create Mermaid diagrams** for each feature (provided above)
2. **Create ER Diagram** showing database relationships
3. **Create State Machine diagram** for order status flow
4. **Create Component diagram** showing system architecture

Each sequence diagram shows:
- **Actors**: User, Browser, Django App, Database
- **Interactions**: Numbered steps with data flow arrows
- **Decisions**: Conditional branches (if/else)
- **Data**: What's passed between components
- **Results**: Page renders or redirects

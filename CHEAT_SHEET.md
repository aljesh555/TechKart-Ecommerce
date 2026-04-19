# TechKart Project - One-Page Visual Cheat Sheet

## 🎯 Project at a Glance

**TechKart** = Django e-commerce for tech products with cart, checkout, recommendations, and order tracking.

- **Backend**: Django 6.0.1 | **Database**: SQLite | **Frontend**: HTML/CSS
- **Users**: 1,000s of products | **Features**: 16 views | **Models**: 7 database tables
- **Security**: Session-based auth | **Scalability**: Built for growth

---

## 📊 Database Models Map

```
┌──────────────┐      ┌──────────────┐
│    User      │◄─────┼─────► Cart   │ (1:1)
│ (Django)     │      └──────────────┘
│              │           1▼Many
└──────┬───────┘      ┌──────────────┐
       │Many           │  CartItem    │
       │               ├─ product_id │
       ├──────────────►├─ quantity   │
       │ (Order)       └──────────────┘
       │
       ▼
   ┌──────────────┐      ┌──────────────┐
   │   Order      │      │  OrderItem   │ (snapshot)
   ├─ user_id    │◄─────┼─ product_id │
   ├─ address    │ 1Many│─ price      │
   ├─ status     │      │─ quantity   │
   └──────────────┘      └──────────────┘

Category ─────Many────► Product ──────Many────► CartItem
                        (tags, price)            & OrderItem
```

---

## 🔄 Three Main User Flows

### Flow 1: BROWSE & ADD TO CART
```
Home ──► Categories ──► Products ──► Product Detail
                        (search)    (+ recommendations)
                           │
                           ▼
                    [ADD TO CART] ──────► View Cart
                           │                  │
                           ◄──────────────────┘
                                    │
                            [CHECKOUT] (multiple items)
                                    │
                                    ▼
                              Order Success
```

### Flow 2: BUY NOW (Single Item)
```
Home ──► Product Detail ──► [BUY NOW]
                                    │
                         (skip cart)│
                                    ▼
                         Shipping Form
                                    │
                                    ▼
                             Order Success
```

### Flow 3: AUTH FLOW
```
Register ──► Login ──► [Authenticated Session] ──► Logout
 (new user)  (login)    (lasts until logout)
```

---

## 🌐 All 16 Views (URL Mapping)

### PUBLIC VIEWS (No login needed)
```
GET  /                      → HomeView               (8 products + 6 categories)
GET  /categories/           → CategoryListView       (all categories)
GET  /category/<id>/        → CategoryProductsView   (products in category)
GET  /products/             → ProductListView        (search: ?q=keyword)
GET  /product/<id>/         → ProductDetailView      (product + top 4 recommendations)
GET  /register/             → RegisterView           (show form)
POST /register/             → RegisterView           (create user)
GET  /login/                → LoginView              (show form)
POST /login/                → LoginView              (authenticate)
GET  /logout/               → LogoutView             (destroy session)
```

### PROTECTED VIEWS (Login required ⚠️)
```
GET  /cart/                 → ViewCartView           (show cart items + total)
GET  /cart/add/<id>/        → AddToCartView          (add product, increment qty)
POST /cart/update/<id>/     → UpdateCartView         (action=inc/dec/remove)
POST /cart/remove/<id>/     → RemoveFromCartView     (delete CartItem)
GET  /checkout/             → CheckoutView           (show cart + form)
POST /checkout/             → CheckoutView           (create Order)
GET  /buy/<id>/             → BuyNowCheckoutView     (show form, single item)
POST /buy/<id>/             → BuyNowCheckoutView     (create Order)
GET  /order/success/<id>/   → OrderSuccessView       (show confirmation)
GET  /orders/               → OrderHistoryView       (all past orders)
```

---

## 💡 Key Operations & Code

### ADD PRODUCT TO CART
```python
# GET /cart/add/5/
cart, _ = Cart.objects.get_or_create(user=user)
item, created = CartItem.objects.get_or_create(cart=cart, product=product)
if not created:
    item.quantity += 1
    item.save()
# Result: CartItem with qty=1 or qty increased
```

### VIEW CART TOTALS
```python
# GET /cart/
cart = Cart.objects.get(user=user)
total = cart.get_total()        # Sum of (price × qty)
count = cart.get_item_count()   # Sum of quantities
```

### CREATE ORDER (CHECKOUT)
```python
# POST /checkout/
order = Order.objects.create(
    user=user,
    full_name=form['name'],
    phone=form['phone'],
    address=form['address'],
    total=cart.get_total()
)
for item in cart.items.all():
    OrderItem.objects.create(
        order=order,
        product=item.product,
        quantity=item.quantity,
        price=item.product.price  # SNAPSHOT
    )
cart.items.all().delete()  # Clear cart
```

### SEARCH PRODUCTS
```python
# GET /products/?q=headphones
products = Product.objects.filter(
    Q(name__icontains=query) |
    Q(description__icontains=query) |
    Q(tags__icontains=query)
)
```

### GET RECOMMENDATIONS
```python
# GET /product/5/
candidates = Product.objects.filter(
    Q(category=product.category) | 
    Q(tags__icontains=tags)
).exclude(id=product.id)

scored = [(c, compute_match_score(product, c)) 
          for c in candidates]
top_4 = sorted(scored, key=lambda x: x[1], 
               reverse=True)[:4]
```

---

## 🎯 Recommendation Scoring (0-100 pts)

```
Score = (common_tags / source_tags) × 50  +
        (same_category ? 20 : 0)           +
        (20 × (1 - price_diff%))           +
        min(10, common_words × 5)

Example: 
  Source: "Wireless Headphones" ($50, Audio, tags: wireless,bluetooth)
  
  ✓ "Bluetooth Earbuds" ($45, Audio)
    Tags: 2/3 = 33 pts | Category: 20 pts | Price: 18 pts | Name: 5 pts = 76 pts
    RECOMMENDED!
    
  ✗ "Phone Charger" ($40, Accessories)
    Tags: 0/3 = 0 pts | Category: 0 pts | Price: 16 pts | Name: 0 pts = 16 pts
    NOT RECOMMENDED!
```

---

## 🔐 Authentication & Permissions

```
┌─────────────────────────────────┐
│ User NOT Authenticated          │
├─────────────────────────────────┤
│ ✓ Can: Browse, Search, Register │
│ ✗ Cannot: Cart, Checkout, Orders│
│                                 │
│ Action: Try protected view ─────┼──► Redirect to /login/
└─────────────────────────────────┘

┌─────────────────────────────────┐
│ User Authenticated              │
├─────────────────────────────────┤
│ ✓ Can: Everything               │
│ ✓ Session token in cookie       │
│ ✓ Cart auto-created on first add│
│                                 │
│ Action: Logout ─────────────────┼──► Session destroyed
└─────────────────────────────────┘

┌─────────────────────────────────┐
│ Staff/Admin User                │
├─────────────────────────────────┤
│ ✗ Cannot: Use user panel        │
│ ✓ Can: Use /admin/ (Django)     │
│                                 │
│ Action: Try login ──────────────┼──► Error message
└─────────────────────────────────┘
```

---

## 📋 Order Lifecycle

```
PENDING → CONFIRMED → DELIVERED → [Complete]
   ↓           ↓
[CANCELLED]    └─ [CANCELLED]

Status Meanings:
• pending   = Just created, awaiting admin confirmation
• confirmed = Admin approved, ready to ship
• delivered = Customer received goods
• cancelled = Order voided (refund processing)
```

---

## 🔄 Cart vs Order Comparison

```
┌──────────────────────┬─────────────────────┬─────────────────────┐
│ Aspect               │ Cart                │ Order               │
├──────────────────────┼─────────────────────┼─────────────────────┤
│ Persistence          │ Temporary (cleared) │ Permanent (history) │
│ Items Type           │ CartItem            │ OrderItem           │
│ Price                │ Current (dynamic)   │ Snapshot (static)   │
│ Modification         │ Add/Remove/Update   │ Read-only           │
│ Quantity Limit       │ No limit            │ Locked at purchase  │
│ Database Cleanup     │ On checkout         │ Never              │
│ Purpose              │ Shopping            │ History/Audit       │
└──────────────────────┴─────────────────────┴─────────────────────┘
```

---

## 📂 File Structure Essentials

```
techkart/
│
├── store/                         # Main app
│   ├── models.py              # 7 Models: User(django), Category, Product,
│   │                          #           Cart, CartItem, Order, OrderItem
│   ├── views.py               # 16 View classes
│   ├── urls.py                # URL → View routing
│   ├── recommendation.py       # Scoring algorithm
│   ├── admin_site.py          # Admin interface
│   ├── templates/store/       # 10 HTML templates
│   │   ├── base.html          # Master template
│   │   ├── home.html          # Homepage
│   │   ├── product_detail.html# Product + recommendations
│   │   ├── cart.html          # Shopping cart
│   │   ├── checkout.html      # Multi-item checkout
│   │   ├── checkout_single.html# Buy now form
│   │   ├── order_success.html # Confirmation
│   │   ├── order_history.html # Past orders
│   │   ├── login.html         # Login form
│   │   └── register.html      # Signup form
│   └── migrations/            # Database migrations
│
├── techkart/                    # Project config
│   ├── settings.py             # Django settings
│   ├── urls.py                 # Main URL config
│   └── wsgi.py                 # WSGI config
│
├── db.sqlite3                   # SQLite database
├── manage.py                    # Django CLI
└── myenv/                       # Virtual environment
```

---

## ⚡ Quick Commands

```bash
# Setup & Run
source myenv/bin/activate           # Activate venv
python manage.py runserver          # Start server

# Database
python manage.py migrate            # Apply migrations
python manage.py makemigrations     # Create migrations
python manage.py shell              # Python shell

# Admin
python manage.py createsuperuser   # Create admin user

# Cleanup
python manage.py flush              # Clear database
rm db.sqlite3                       # Delete database
```

---

## 🧪 Test User Scenarios

### Scenario 1: New User
```
1. Visit / (browse as guest)
2. Click Register
3. Enter username, email, password
4. Click Submit → Redirected to login
5. Enter credentials
6. Logged in! Session created
```

### Scenario 2: Shopping Flow
```
1. Login
2. Search "headphones"
3. View product detail (see 4 recommendations)
4. Add to cart
5. Add more items
6. View cart
7. Update quantities
8. Checkout
9. Enter address
10. Confirm → Order Created!
```

### Scenario 3: Buy Now
```
1. Login
2. View product
3. Click "Buy Now"
4. Enter address (quick form)
5. Confirm → Order Created!
(Cart unaffected)
```

### Scenario 4: View History
```
1. Login
2. Click "My Orders"
3. See all past orders (newest first)
4. Click order → See details & items
```

---

## 📈 Data Flow Diagram

```
┌─────────────┐
│   Browser   │
│  (User UI)  │
└──────┬──────┘
       │ HTTP Request
       │ (GET/POST)
       ▼
┌──────────────────────────┐
│   Django Application     │
│  - URL Router            │
│  - 16 View Classes       │
│  - Business Logic        │
│  - Recommendations       │
└──────┬───────────────────┘
       │ Query/Update
       │ (ORM)
       ▼
┌──────────────────────────┐
│  SQLite Database         │
│  - 7 Model Tables        │
│  - Relationships (FKs)   │
│  - Indices               │
└──────────────────────────┘
       │ (Results)
       ▼
┌──────────────────────────┐
│   Template Engine        │
│  - Render HTML           │
│  - Pass Context Data     │
└──────┬───────────────────┘
       │ HTML Response
       │
       ▼
┌─────────────┐
│   Browser   │
│  (View)     │
└─────────────┘
```

---

## 🚀 Performance Tips

```
1. Use select_related() for ForeignKeys
2. Use prefetch_related() for reverse relations
3. Cache frequently accessed data
4. Index database foreign keys
5. Optimize product images
6. Use database indexes on search fields
7. Limit products per page
8. Cache recommendation scores (optional)
```

---

## 🐛 Common Issues

| Issue | Cause | Fix |
|-------|-------|-----|
| "Not logged in" | @login_required | User must register & login |
| Cart empty at checkout | Validation failed | Check form fields |
| Recommendations all 0 pts | No matching tags | Add tags to products |
| Admin denied access | is_staff=True | Use /admin/ instead |
| Old prices in order | Normal | Price snapshots working |
| Cart persists after logout | Browser cache | Clear cookies |

---

## ✅ Quality Checklist

- ✓ 16 views fully functional
- ✓ Database migrations applied
- ✓ Authentication working
- ✓ Cart operations complete
- ✓ Checkout flows (both types) working
- ✓ Recommendations calculating
- ✓ Order history tracking
- ✓ Admin interface functional
- ✓ Media upload working
- ✓ Search functional

---

## 📖 Read Documentation

| Need | File | Time |
|------|------|------|
| Complete overview | SEQUENCE_DIAGRAMS_GUIDE.md | 45 min |
| Visual flows | MERMAID_DIAGRAMS.md | 20 min |
| Code reference | DEVELOPER_QUICK_REFERENCE.md | 15 min |
| Index & guide | README_DOCUMENTATION.md | 5 min |

---

**This one-page guide covers 80% of what you need to know about TechKart!**

For deeper details, refer to the full documentation files in the project root.

---

*Last Updated: April 12, 2026*
*Project: TechKart E-Commerce v1.0*
*Status: Production Ready ✅*

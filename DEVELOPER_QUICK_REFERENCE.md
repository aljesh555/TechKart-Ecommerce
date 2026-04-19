# TechKart Project - Developer Quick Reference Guide

## 🚀 Quick Start

### Project Structure
```
techkart/
├── manage.py           # Django CLI
├── db.sqlite3          # SQLite Database
├── store/              # Main app
│   ├── models.py       # User, Category, Product, Cart, Order
│   ├── views.py        # 15 View classes
│   ├── urls.py         # URL routing
│   └── templates/      # HTML files
└── techkart/           # Project config
    ├── settings.py     # Django settings
    ├── urls.py         # Main URL config
    └── wsgi.py         # WSGI config
```

### Run the Project
```bash
# Activate virtual environment
source myenv/bin/activate

# Run development server
python manage.py runserver

# Visit http://localhost:8000/
```

---

## 📊 Database Models Reference

### **User** (Django built-in)
```python
id, username, email, password, is_staff, is_active, date_joined, ...
```

### **Category**
```python
id, name, description, image
```

### **Product**
```python
id, name, price, image, category_id, description, tags, created_at
```

### **Cart** (1:1 with User)
```python
id, user_id, created_at

Methods:
- get_total()        → Sum of all CartItem subtotals
- get_item_count()   → Sum of all CartItem quantities
```

### **CartItem**
```python
id, cart_id, product_id, quantity

Methods:
- get_subtotal()     → product.price × quantity
```

### **Order**
```python
id, user_id, full_name, phone, address, status, total, created_at

Status options:
- 'pending'   → Just created
- 'confirmed' → Admin confirmed
- 'delivered' → Customer received
- 'cancelled' → Order cancelled
```

### **OrderItem**
```python
id, order_id, product_id, quantity, price (snapshot)

Methods:
- get_subtotal()     → price × quantity (uses purchase price)
```

---

## 🎯 All Views (15 Total)

### **Public Views** (No authentication)

#### 1️⃣ HomeView
- **URL**: `/`
- **Method**: GET
- **Returns**: 6 categories + 8 latest products
- **Temple**: `home.html`

#### 2️⃣ CategoryListView
- **URL**: `/categories/`
- **Method**: GET
- **Returns**: All categories
- **Template**: `category_list.html`

#### 3️⃣ CategoryProductsView
- **URL**: `/category/<int:id>/`
- **Method**: GET
- **Returns**: Products in category
- **Template**: `category_products.html`

#### 4️⃣ ProductListView
- **URL**: `/products/`
- **Method**: GET
- **Params**: `?q=keyword` (search)
- **Returns**: All/filtered products
- **Template**: `product_list.html`

#### 5️⃣ ProductDetailView
- **URL**: `/product/<int:product_id>/`
- **Method**: GET
- **Returns**: Product + top 4 recommendations
- **Template**: `product_detail.html`

#### 6️⃣ RegisterView
- **URL**: `/register/`
- **Methods**: GET (show form), POST (create user)
- **Template**: `register.html`
- **Redirects**: → `/login/` after success

#### 7️⃣ LoginView
- **URL**: `/login/`
- **Methods**: GET (show form), POST (authenticate)
- **Template**: `login.html`
- **Redirects**: → `/` after success
- **Error**: Blocks staff from user panel

#### 8️⃣ LogoutView
- **URL**: `/logout/`
- **Method**: GET
- **Redirects**: → `/` (home)
- **Effect**: Destroys session

---

### **Protected Views** (Authentication required - @login_required)

#### 9️⃣ AddToCartView
- **URL**: `/cart/add/<int:product_id>/`
- **Method**: GET
- **Logic**: Get/create CartItem (increment if exists)
- **Redirects**: → `/product/<id>/`
- **Side Effects**: Creates Cart + CartItem

#### 🔟 ViewCartView
- **URL**: `/cart/`
- **Method**: GET
- **Returns**: User's cart with all CartItems
- **Template**: `cart.html`

#### 1️⃣1️⃣ UpdateCartView
- **URL**: `/cart/update/<int:item_id>/`
- **Method**: POST
- **Params**: `action=increase|decrease|remove`
- **Logic**: Modify CartItem quantity or delete
- **Redirects**: → `/cart/`

#### 1️⃣2️⃣ RemoveFromCartView
- **URL**: `/cart/remove/<int:item_id>/`
- **Method**: POST
- **Logic**: Delete CartItem
- **Redirects**: → `/cart/`

#### 1️⃣3️⃣ CheckoutView (Cart → Order)
- **URL**: `/checkout/`
- **Methods**: 
  - GET: Show checkout form with cart summary
  - POST: Create Order + OrderItems, clear cart
- **Template**: `checkout.html`
- **Redirects**: → `/order/success/<order_id>/`
- **Validation**: Full name, phone, address required

#### 1️⃣4️⃣ BuyNowCheckoutView (Single item)
- **URL**: `/buy/<int:product_id>/`
- **Methods**:
  - GET: Show quick checkout form
  - POST: Create Order + 1 OrderItem
- **Template**: `checkout_single.html`
- **Redirects**: → `/order/success/<order_id>/`
- **Validation**: Full name, phone, address required
- **Note**: Cart not affected

#### 1️⃣5️⃣ OrderSuccessView
- **URL**: `/order/success/<int:order_id>/`
- **Method**: GET
- **Returns**: Order confirmation + items
- **Template**: `order_success.html`

#### 1️⃣6️⃣ OrderHistoryView
- **URL**: `/orders/`
- **Method**: GET
- **Returns**: All user's orders (newest first)
- **Template**: `order_history.html`

---

## 🔄 Main User Flows

### **Flow 1: Browse & Purchase (with Cart)**
```
Home → Categories → Product Detail → 
Add to Cart (+) → Add to Cart (+) → 
View Cart → Checkout → Order Success
```

### **Flow 2: Quick Purchase (Buy Now)**
```
Home → Product Detail → Buy Now → Order Success
(Cart not used)
```

### **Flow 3: User Registration & Auth**
```
Visit → Register → Login → Browse → 
Add to Cart → Checkout → Orders → Logout
```

---

## 🎨 Recommendation Algorithm

### **How It Works**
When viewing a product, the app recommends similar products by scoring each candidate based on:

### **Scoring Formula**
```
TOTAL SCORE = 
  (Tag Match / Source Tags) × 50 +
  (Same Category ? 20 : 0) +
  max(0, 20 × (1 - |Price Diff| / Source Price)) +
  min(10, Common Words × 5)

Maximum: 100 points

Return: Top 4 products by score
```

### **Example**
**Source Product**: "Wireless Bluetooth Headphones" ($50)
- Tags: wireless, bluetooth, audio
- Category: Audio
- Price: $50

**Candidate 1**: "Bluetooth Earbuds" ($45)
- Tags: bluetooth, audio
- Category: Audio
- Match Score:
  - Tag overlap: 2/3 = 67% × 50 = 33 pts
  - Category: Same = 20 pts
  - Price: |50-45|/50 = 10% × 20 = 18 pts
  - Name: "Bluetooth" + "audio" = 2 words × 5 = 10 pts
  - **Total: 81 points** ✓

**Candidate 2**: "Laptop Charger" ($40)
- Tags: charger, power
- Category: Accessories
- Match Score:
  - Tag overlap: 0/3 = 0 pts
  - Category: Different = 0 pts
  - Price: |50-40|/50 = 20% × 20 = 16 pts
  - Name: No match = 0 pts
  - **Total: 16 points** ✗

---

## 🔐 Authentication & Security

### **Login Required Views**
```python
@login_required(login_url='login')
decorator applied to:
- AddToCartView
- ViewCartView
- UpdateCartView
- RemoveFromCartView
- CheckoutView
- BuyNowCheckoutView
- OrderSuccessView
- OrderHistoryView
```

### **Admin Blocking**
```python
if user.is_staff:
    # Cannot use user panel
    # Must use /admin/ instead
    Show error: "Admins must use admin panel"
```

### **Session Management**
- Session created after successful login
- Stored in browser cookies
- Server validates on each protected view
- Destroyed on logout

---

## 📝 Common Tasks & Code

### **Get User's Cart**
```python
cart, created = Cart.objects.get_or_create(user=request.user)
items = cart.items.all()
total = cart.get_total()
count = cart.get_item_count()
```

### **Create Order from Cart**
```python
# Validate cart not empty
if not cart or cart.items.count() == 0:
    return error

# Create order
order = Order.objects.create(
    user=request.user,
    full_name=request.POST['full_name'],
    phone=request.POST['phone'],
    address=request.POST['address'],
    total=cart.get_total(),
    status='pending'
)

# Create order items (snapshot prices)
for item in cart.items.all():
    OrderItem.objects.create(
        order=order,
        product=item.product,
        quantity=item.quantity,
        price=item.product.price  # Price at purchase time
    )

# Clear cart
cart.items.all().delete()
```

### **Search Products**
```python
from django.db.models import Q

query = request.GET.get('q', '').strip()
products = Product.objects.filter(
    Q(name__icontains=query) |
    Q(description__icontains=query) |
    Q(tags__icontains=query)
)
```

### **Get Recommendations**
```python
from store.views import compute_match_score

# Get candidates
candidates = Product.objects.filter(
    Q(category=product.category) | 
    Q(tags__icontains=product.tags)
).exclude(id=product.id).distinct()

# Score them
scored = sorted(
    [(c, compute_match_score(product, c)) for c in candidates],
    key=lambda x: x[1],
    reverse=True
)[:4]  # Top 4
```

---

## 🐛 Debugging Tips

### **Check if User Authenticated**
```python
request.user.is_authenticated  # True/False
request.user.id                # User ID or None
request.user.username          # Username string
```

### **Check Cart Status**
```python
cart = Cart.objects.filter(user=request.user).first()
if cart:
    print(f"Items: {cart.get_item_count()}")
    print(f"Total: ${cart.get_total()}")
    for item in cart.items.all():
        print(f"  - {item.product.name}: {item.quantity}x")
```

### **Check Order Status**
```python
order = Order.objects.get(id=42)
print(f"Order #{order.id}: {order.status}")
print(f"Total: ${order.total}")
for item in order.items.all():
    print(f"  - {item.product.name}: {item.quantity}x @ ${item.price}")
```

### **Test Authentication**
```bash
# Django shell
python manage.py shell

from django.contrib.auth.models import User
user = User.objects.get(username='testuser')
print(user.is_authenticated)  # Should be True
print(user.cart)              # If has cart
print(user.orders.all())      # All orders
```

---

## 📁 URL Mapping Reference

| URL | View | Auth | Purpose |
|-----|------|------|---------|
| `/` | HomeView | No | Home page |
| `/categories/` | CategoryListView | No | All categories |
| `/category/<id>/` | CategoryProductsView | No | Category products |
| `/products/` | ProductListView | No | All products + search |
| `/product/<id>/` | ProductDetailView | No | Product details |
| `/register/` | RegisterView | No | Sign up |
| `/login/` | LoginView | No | Sign in |
| `/logout/` | LogoutView | No | Sign out |
| `/cart/` | ViewCartView | **✓** | View cart |
| `/cart/add/<id>/` | AddToCartView | **✓** | Add to cart |
| `/cart/update/<id>/` | UpdateCartView | **✓** | Update quantity |
| `/cart/remove/<id>/` | RemoveFromCartView | **✓** | Remove item |
| `/checkout/` | CheckoutView | **✓** | Checkout cart |
| `/buy/<id>/` | BuyNowCheckoutView | **✓** | Quick checkout |
| `/order/success/<id>/` | OrderSuccessView | **✓** | Confirmation |
| `/orders/` | OrderHistoryView | **✓** | Order history |
| `/admin/` | Django Admin | **✓** (staff) | Admin panel |

---

## 🎯 Key Concepts

### **Cart vs Order**
| Aspect | Cart | Order |
|--------|------|-------|
| **Persistence** | Temporary | Permanent |
| **Scope** | Per user session | Historical record |
| **Items** | CartItem (quantities flexible) | OrderItem (price snapshot) |
| **Modification** | Can add/remove/update | Immutable (for history) |
| **Deletion** | Cleared on checkout | Retained in system |

### **Add to Cart vs Buy Now**
| Aspect | Add to Cart | Buy Now |
|--------|-------------|---------|
| **Flow** | Product → Cart → Checkout | Product → Checkout |
| **Items** | Multiple (accumulated) | Single |
| **Cart Used** | Yes | No |
| **Review** | Full cart review | Quick form only |
| **Speed** | Slower (3+ steps) | Faster (2 steps) |

### **Price Snapshot**
- **Why**: Protects order history from future price changes
- **When**: Captured at purchase time in OrderItem.price
- **Impact**: If product price decreases later, order still shows original price
- **User benefit**: Transparency of what they actually paid

### **Recommendation Scoring**
- **Type**: Content-based filtering
- **Data**: Tags, category, price, name
- **Result**: Top 4 most similar products
- **Calculation**: Real-time (not cached)
- **Display**: On product detail page

---

## 💡 Development Workflow

### **Adding a New Feature**

1. **Define Models** (if needed)
   - Add fields to existing model or create new
   - Run migrations

2. **Create Views**
   - Add view class with GET/POST
   - Apply decorators (~login_required~)
   - Define template context

3. **Add URLs**
   - Add path() to urls.py
   - Name the route

4. **Create Templates**
   - HTML file in templates/store/
   - Use {{ context }}
   - Inherit from base.html

5. **Test**
   - Manual testing
   - Check authentication
   - Verify redirects

---

## 🔗 API-like Endpoints

### **Data Flow Examples**

**Example 1: User visits home**
```
GET / 
→ HomeView.get()
→ Query Category (6), Product (8)
→ Render home.html
→ Display home page
```

**Example 2: User adds product to cart**
```
GET /cart/add/5/
→ Check authentication
→ Get/create Cart
→ Get/create CartItem (product #5)
→ Increment quantity if exists
→ Redirect /product/5/
```

**Example 3: User completes purchase**
```
POST /checkout/
→ Validate form data
→ Create Order
→ Create OrderItems (with price snapshot)
→ Delete CartItems
→ Redirect /order/success/<order_id>/
```

---

## 🎓 Learning Path for New Developers

### **Day 1: Understand Structure**
1. Read models.py (understand data relationships)
2. Review ER diagram
3. Explore database tables in admin

### **Day 2: Study Views**
1. Read each view class
2. Understand GET vs POST
3. Trace request flow (URL → View → Template)

### **Day 3: User Flows**
1. Test registration → login
2. Browse products
3. Add to cart → checkout
4. View orders
5. Try Buy Now

### **Day 4: Debug & Customize**
1. Add debug logging
2. Use Django shell
3. Modify templates
4. Add new features

---

## 🚨 Common Issues & Solutions

| Issue | Cause | Solution |
|-------|-------|----------|
| "Not logged in" on cart | @login_required | User must login first |
| Cart is empty at checkout | Cleared in session | Verify CartItems not deleted prematurely |
| Recommendation scores = 0 | No matching tags | Add tags to products |
| Can't checkout | Form validation error | Check all fields populated |
| Admin can't access user panel | is_staff = True | Redirect to /admin/ instead |
| See old product prices in order | Expected behavior | Price snapshot feature |

---

## 📚 References

### **Files to Study**
- [store/models.py](../store/models.py) - Database schemas
- [store/views.py](../store/views.py) - All business logic
- [store/urls.py](../store/urls.py) - URL routing
- [store/recommendation.py](../store/recommendation.py) - Algorithm
- [SEQUENCE_DIAGRAMS_GUIDE.md](./SEQUENCE_DIAGRAMS_GUIDE.md) - Detailed flows
- [MERMAID_DIAGRAMS.md](./MERMAID_DIAGRAMS.md) - Visual diagrams

### **Django Documentation**
- [Models](https://docs.djangoproject.com/en/6.0/topics/db/models/)
- [Views](https://docs.djangoproject.com/en/6.0/topics/http/views/)
- [Class-Based Views](https://docs.djangoproject.com/en/6.0/topics/class-based-views/)
- [Decorators](https://docs.djangoproject.com/en/6.0/topics/http/decorators/)
- [Templates](https://docs.djangoproject.com/en/6.0/topics/templates/)

---

## ✅ Project Checklist

- ✓ User registration & login working
- ✓ Product browse & search functional
- ✓ Recommendations showing top 4 products
- ✓ Add to cart & manage quantities
- ✓ Checkout from cart working
- ✓ Buy now (single product) working
- ✓ Order history displayed
- ✓ Admin can manage products & categories
- ✓ Database migrations applied
- ✓ Media files uploading (products, categories)

---

**Last Updated**: April 12, 2026
**Project**: TechKart E-Commerce
**Version**: 1.0

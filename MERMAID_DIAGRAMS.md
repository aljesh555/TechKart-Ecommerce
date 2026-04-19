# TechKart Visual Sequence Diagrams (Mermaid Format)

## 1. User Registration Flow
```mermaid
sequenceDiagram
    actor User
    participant Browser
    participant Django as Django App
    participant DB as Database

    User->>Browser: Fill form (username, email, pwd)
    Browser->>Django: POST /register/
    Django->>DB: Check if username exists
    DB-->>Django: Exists? (Yes/No)
    
    alt Username Exists
        Django->>Browser: Show error message
        Browser-->>User: Display form with error
    else Username Free
        Django->>DB: CREATE User (create_user)
        DB-->>Django: User created ✓
        Django->>Browser: Redirect to /login/
        Browser-->>User: Show login form
    end
```

## 2. User Login Flow
```mermaid
sequenceDiagram
    actor User
    participant Browser
    participant Django as Django App
    participant DB as Database
    participant Session as Session Store

    User->>Browser: Enter username & password
    Browser->>Django: POST /login/
    Django->>DB: Query User (username)
    DB-->>Django: User object + hashed password
    Django->>Django: Verify password hash
    
    alt Invalid Credentials
        Django->>Browser: Render login form with error
        Browser-->>User: Show error message
    else Valid Credentials
        Django->>Django: Check if user.is_staff
        
        alt User is Staff/Admin
            Django->>Browser: Show "Admins must use admin panel" error
            Browser-->>User: Show error
        else Regular User
            Django->>Session: Create session
            Session-->>Browser: Set session cookie
            Django->>Browser: Redirect to /
            Browser-->>User: Show home page (authenticated)
        end
    end
```

## 3. Home Page Load
```mermaid
sequenceDiagram
    actor User
    participant Browser
    participant Django as Django App
    participant DB as Database

    User->>Browser: Click home / visit root URL
    Browser->>Django: GET /
    Django->>Django: HomeView.get()
    Django->>DB: Query Category.objects.all()[:6]
    DB-->>Django: 6 Category objects
    Django->>DB: Query Product.objects.order_by('-created_at')[:8]
    DB-->>Django: 8 latest Product objects
    
    opt If user authenticated
        Django->>DB: Get cart.get_item_count()
        DB-->>Django: Cart item count
    end
    
    Django->>Browser: Render home.html (categories, products, cart_count)
    Browser-->>User: Display home page with products
```

## 4. Product Search
```mermaid
sequenceDiagram
    actor User
    participant Browser
    participant Django as Django App
    participant DB as Database

    User->>Browser: Search for "headphones"
    Browser->>Django: GET /products/?q=headphones
    Django->>Django: Extract query: q="headphones"
    Django->>DB: Query products WHERE<br/>name ILIKE %headphones%<br/>OR description ILIKE %headphones%<br/>OR tags ILIKE %headphones%
    DB-->>Django: Matching Product objects
    Django->>Browser: Render product_list.html (results)
    Browser-->>User: Display search results
```

## 5. Product Details with Recommendations
```mermaid
sequenceDiagram
    actor User
    participant Browser
    participant Django as Django App
    participant DB as Database
    participant Engine as Recommendation<br/>Engine

    User->>Browser: Click product "Wireless Headphones"
    Browser->>Django: GET /product/5/
    Django->>DB: Query Product where id=5
    DB-->>Django: Product object (with tags, category, price)
    
    Django->>DB: Query candidates WHERE<br/>category=same OR tags match
    DB-->>Django: Candidate products list
    
    Django->>Engine: compute_match_score (src, candidate)<br/>for each candidate
    Engine->>Engine: Calculate scores:<br/>- Tags match (50 pts)<br/>- Category (20 pts)<br/>- Price (20 pts)<br/>- Name (10 pts)
    Engine-->>Django: Scored candidates
    
    Django->>Django: Sort by score, take top 4
    Django->>Browser: Render product_detail.html<br/>(product + top 4 recommendations)
    Browser-->>User: Display product with recommendations
```

## 6. Add to Cart Flow
```mermaid
sequenceDiagram
    actor User
    participant Browser
    participant Django as Django App
    participant DB as Database

    User->>Browser: Click "Add to Cart"
    Browser->>Django: GET /cart/add/5/
    
    Django->>Django: Check @login_required
    alt User NOT authenticated
        Django->>Browser: Redirect /login/
        Browser-->>User: Show login form
    else User authenticated
        Django->>DB: Get or Create Cart(user=current_user)
        DB-->>Django: Cart object
        
        Django->>DB: Get Product where id=5
        DB-->>Django: Product object
        
        Django->>DB: Get or Create CartItem(cart, product)
        alt CartItem newly created
            DB-->>Django: CartItem (qty=1)
        else CartItem already exists
            Django->>DB: Increment quantity += 1
            DB-->>Django: CartItem updated
        end
        
        Django->>Browser: Show success message
        Django->>Browser: Redirect /product/5/
        Browser-->>User: Back on product page
    end
```

## 7. View Cart
```mermaid
sequenceDiagram
    actor User
    participant Browser
    participant Django as Django App
    participant DB as Database

    User->>Browser: Click "View Cart"
    Browser->>Django: GET /cart/
    
    Django->>Django: Check @login_required
    alt NOT authenticated
        Django->>Browser: Redirect /login/
    else Authenticated
        Django->>DB: Get or Create Cart(user=current_user)
        DB-->>Django: Cart + all CartItems
        
        loop For each CartItem
            Django->>Django: Calculate subtotal<br/>(price × quantity)
        end
        
        Django->>Django: Calculate total<br/>(sum all subtotals)
        Django->>Django: Calculate item_count<br/>(sum quantities)
        
        Django->>Browser: Render cart.html<br/>(items, subtotals, total, count)
        Browser-->>User: Display cart page
    end
```

## 8. Update Cart Quantity
```mermaid
sequenceDiagram
    actor User
    participant Browser
    participant Django as Django App
    participant DB as Database

    User->>Browser: Click increase/decrease/remove
    Browser->>Django: POST /cart/update/3/<br/>action=increase
    
    Django->>DB: Get CartItem where id=3
    DB-->>Django: CartItem object
    
    alt action == "increase"
        Django->>DB: quantity += 1, save()
    else action == "decrease"
        alt quantity > 1
            Django->>DB: quantity -= 1, save()
        else quantity == 1
            Django->>DB: DELETE CartItem
        end
    else action == "remove"
        Django->>DB: DELETE CartItem
    end
    
    Django->>Browser: Redirect /cart/
    Browser-->>User: Show updated cart
```

## 9. Checkout Flow (Cart to Order)
```mermaid
sequenceDiagram
    actor User
    participant Browser
    participant Django as Django App
    participant DB as Database

    User->>Browser: Click "Checkout"
    Browser->>Django: GET /checkout/
    
    Django->>DB: Get Cart(user=current_user)
    DB-->>Django: Cart + items
    
    alt Cart is empty
        Django->>Browser: Show error, redirect /cart/
    else Cart has items
        Django->>Browser: Render checkout.html<br/>(cart items, form)
        Browser-->>User: Show checkout page
    end
    
    User->>Browser: Fill form & submit<br/>(name, phone, address)
    Browser->>Django: POST /checkout/
    
    Django->>Django: Validate fields<br/>(all required)
    alt Any field empty
        Django->>Browser: Render with error message
        Browser-->>User: Show form again
    else All fields valid
        Django->>DB: CREATE Order<br/>(user, name, phone, address, total)
        DB-->>Django: Order #42 created
        
        loop For each CartItem
            Django->>DB: CREATE OrderItem<br/>(order, product, quantity, price)
        end
        DB-->>Django: All OrderItems created
        
        Django->>DB: DELETE all CartItems
        DB-->>Django: Cart cleared
        
        Django->>Browser: Redirect /order/success/42/
        Browser-->>User: Show order confirmation
    end
```

## 10. Buy Now (Direct Checkout)
```mermaid
sequenceDiagram
    actor User
    participant Browser
    participant Django as Django App
    participant DB as Database

    User->>Browser: Click "Buy Now" on product
    Browser->>Django: GET /buy/5/
    
    Django->>DB: Get Product where id=5
    DB-->>Django: Product object
    
    Django->>Browser: Render checkout_single.html<br/>(product details, form)
    Browser-->>User: Show quick checkout
    
    User->>Browser: Fill form & submit
    Browser->>Django: POST /buy/5/
    
    Django->>Django: Validate fields
    alt Invalid
        Django->>Browser: Render with error
        Browser-->>User: Show form again
    else Valid
        Django->>DB: CREATE Order<br/>(user, name, phone, address, total=product.price)
        DB-->>Django: Order #43 created
        
        Django->>DB: CREATE OrderItem<br/>(order, product, qty=1, price)
        DB-->>Django: OrderItem created
        
        Note over Django: Cart is NOT affected<br/>(No CartItems used)
        
        Django->>Browser: Redirect /order/success/43/
        Browser-->>User: Show order confirmation
    end
```

## 11. Order Success & History
```mermaid
sequenceDiagram
    actor User
    participant Browser
    participant Django as Django App
    participant DB as Database

    User->>Browser: Click "View Order"
    Browser->>Django: GET /order/success/42/
    
    Django->>DB: Query Order where id=42 AND user=current_user
    DB-->>Django: Order object + details
    
    Django->>DB: Get all OrderItems for order
    DB-->>Django: List of OrderItems
    
    Django->>Browser: Render order_success.html
    Browser-->>User: Display order details
    
    autonumber off
    Note over User,Browser: Later...
    
    User->>Browser: Click "Order History"
    Browser->>Django: GET /orders/
    
    Django->>DB: Query all Orders WHERE user=current_user<br/>ORDER BY created_at DESC
    DB-->>Django: List of orders (newest first)
    
    Django->>Browser: Render order_history.html
    Browser-->>User: Display all past orders
```

## 12. Category Browsing
```mermaid
sequenceDiagram
    actor User
    participant Browser
    participant Django as Django App
    participant DB as Database

    User->>Browser: Click "Categories"
    Browser->>Django: GET /categories/
    
    Django->>DB: Query Category.objects.all()
    DB-->>Django: All categories
    
    Django->>Browser: Render category_list.html
    Browser-->>User: Display all categories
    
    User->>Browser: Click on category "Audio"
    Browser->>Django: GET /category/3/
    
    Django->>DB: Get Category where id=3
    DB-->>Django: Category object
    
    Django->>DB: Query Product WHERE category=3
    DB-->>Django: Products in category
    
    Django->>Browser: Render category_products.html
    Browser-->>User: Display products in category
```

## 13. Complete User Journey (New User to Order)
```mermaid
sequenceDiagram
    actor User
    participant Web as Web Browser
    participant App as Django App
    participant DB as Database

    User->>Web: Visit website
    Web->>App: GET /
    App->>Web: Show home
    
    User->>Web: Click "Register"
    Web->>App: Register form
    User->>Web: Submit form
    Web->>App: POST /register/
    App->>DB: Create user
    App->>Web: Redirect /login/
    
    User->>Web: Enter credentials
    Web->>App: POST /login/
    App->>App: Authenticate
    App->>Web: Set session + Redirect /
    
    User->>Web: Browse products
    Web->>App: GET /products/
    App->>Web: Show products
    
    User->>Web: View product details
    Web->>App: GET /product/5/
    App->>Web: Show product + recommendations
    
    User->>Web: Click "Add to Cart"
    Web->>App: GET /cart/add/5/
    App->>DB: Create CartItem
    App->>Web: Redirect product page
    
    User->>Web: Add more items
    Note over User: (repeat for more products)
    
    User->>Web: Click "View Cart"
    Web->>App: GET /cart/
    App->>Web: Show cart
    
    User->>Web: Click "Checkout"
    Web->>App: GET /checkout/
    App->>Web: Show checkout form
    
    User->>Web: Fill shipping info & submit
    Web->>App: POST /checkout/
    App->>DB: Create Order + OrderItems
    App->>DB: Clear cart
    App->>Web: Redirect order success
    
    App->>Web: Show order confirmation
    Web-->>User: ✓ Order Complete!
```

## 14. Recommendation Scoring Algorithm (Detailed)
```mermaid
graph TD
    A["Product Detail Page<br/>Display Product #5"] --> B["Extract Product Data<br/>- Tags<br/>- Category<br/>- Price<br/>- Name"]
    
    B --> C["Query Candidate Products<br/>WHERE category=same<br/>OR tags match<br/>EXCLUDE self"]
    
    C --> D["For Each Candidate"]
    
    D --> E["Tag Matching Score"]
    E --> E1["Common tags / Total source tags<br/>× 50 points<br/>Max: 50 pts"]
    
    D --> F["Category Match Score"]
    F --> F1["If same category<br/>+ 20 points"]
    
    D --> G["Price Proximity Score"]
    G --> G1["Price diff % × 20<br/>If diff ≤ 100%<br/>Max: 20 pts"]
    
    D --> H["Name Overlap Score"]
    H --> H1["Common words > 2 chars<br/>× 5 × min(10)<br/>Max: 10 pts"]
    
    E1 --> I["Total Score = Sum of all<br/>Capped at 100 points"]
    F1 --> I
    G1 --> I
    H1 --> I
    
    I --> J["Sort Candidates by Score<br/>Descending"]
    
    J --> K["Select Top 4"]
    
    K --> L["Render Product Detail<br/>with Recommendations"]
```

## 15. Database Relationships (ER Diagram)
```mermaid
erDiagram
    USER ||--o{ CART : has
    USER ||--o{ ORDER : places
    CART ||--o{ CARTITEM : contains
    CARTITEM }o--|| PRODUCT : "for"
    PRODUCT }o--|| CATEGORY : "in"
    ORDER ||--o{ ORDERITEM : contains
    ORDERITEM }o--|| PRODUCT : "snapshots"
    
    USER {
        int id PK
        string username
        string email
        string password
        boolean is_staff
    }
    
    CATEGORY {
        int id PK
        string name
        text description
        image image
    }
    
    PRODUCT {
        int id PK
        string name
        decimal price
        image image
        int category_id FK
        text description
        string tags
        datetime created_at
    }
    
    CART {
        int id PK
        int user_id FK "1:1"
        datetime created_at
    }
    
    CARTITEM {
        int id PK
        int cart_id FK
        int product_id FK
        int quantity
    }
    
    ORDER {
        int id PK
        int user_id FK
        string full_name
        string phone
        text address
        string status
        decimal total
        datetime created_at
    }
    
    ORDERITEM {
        int id PK
        int order_id FK
        int product_id FK
        int quantity
        decimal price "snapshot"
    }
```

## 16. Order Lifecycle (State Machine)
```mermaid
stateDiagram-v2
    [*] --> Pending: Order Created
    
    Pending --> Confirmed: Admin confirms
    Pending --> Cancelled: Allow <24h cancellation
    
    Confirmed --> Delivered: Order shipped & received
    Confirmed --> Cancelled: Rare cancellation
    
    Delivered --> [*]: Order Complete
    Cancelled --> [*]: Order Cancelled
    
    note right of Pending
        - Order just created
        - Awaiting admin confirmation
        - Customer can see order
    end note
    
    note right of Confirmed
        - Admin reviewed
        - Payment confirmed
        - Ready to ship
    end note
    
    note right of Delivered
        - Shipped to customer
        - Customer received
        - Order complete
    end note
    
    note right of Cancelled
        - Refund processed / pending
        - Order voided
    end note
```

## 17. Authentication Flow (Protected Views)
```mermaid
graph TD
    A["User Requests Protected View<br/>(e.g., /cart/add/5/)"] --> B{User Authenticated?}
    
    B -->|NO| C["@login_required Decorator<br/>Intercepts Request"]
    C --> D["Redirect to /login/"]
    D --> E["Show Login Form"]
    E --> F["User Logs In"]
    F --> G["Session Created"]
    G --> H["Redirect to Original URL<br/>(/cart/add/5/)"]
    H --> I["Execute View Logic"]
    
    B -->|YES| J["Check Session Valid"]
    J -->|Valid| I
    J -->|Expired| K["Redirect to Login"]
    K --> E
    
    I --> L["Process Request"]
    L --> M["Return Response"]
    M --> N["Render Page/Redirect"]
```

## 18. Cart vs Buy Now Comparison
```mermaid
graph LR
    A["User Journey"] --> B{Choose Path}
    
    B -->|Add to Cart| C1["Add multiple items<br/>to cart over time"]
    C1 --> D1["View Cart<br/>Review all items"]
    D1 --> E1["Checkout Cart<br/>Single order"]
    E1 --> F1["Clear CartItems"]
    F1 --> G1["Order Complete"]
    
    B -->|Buy Now| C2["Direct to checkout<br/>Single item only"]
    C2 --> D2["Quick checkout form<br/>No cart review"]
    D2 --> E2["Create Order<br/>1 OrderItem"]
    E2 --> F2["Cart Unchanged<br/>No CartItems affected"]
    F2 --> G2["Order Complete"]
    
    style E1 fill:#4472C4,color:#fff
    style E2 fill:#ED7D31,color:#fff
```

---

## How to Use These Diagrams

1. **Copy each diagram** into a Mermaid-compatible tool:
   - [Mermaid Live Editor](https://mermaid.live)
   - VS Code with Mermaid extension
   - GitHub README files

2. **Export as**:
   - PNG/SVG (for presentations)
   - PDF (for documentation)

3. **Customize**:
   - Add colors
   - Change actor names
   - Adjust styling

4. **Reference** during:
   - Code reviews
   - New developer onboarding
   - Architecture discussions
   - Bug investigations

---

## Key Insights for Project Understanding

### **User Session Flow**
1. User starts unauthenticated (public views only)
2. Register or login creates session
3. Session cookie stores in browser
4. Protected views check session on each request
5. Logout destroys session

### **Shopping Cart Pattern**
1. **Cart Creation**: Automatic (get_or_create) when user adds first item
2. **Item Management**: Can increase/decrease/remove quantities
3. **Cart Persistence**: Until checkout or manual clear
4. **Checkout**: Creates Order snapshot of cart state

### **Order Creation**
- **Two paths**: Cart checkout OR Buy now (single)
- **Price snapshot**: Stores product price at purchase time
- **Order immutable**: OrderItems don't change prices if product updated

### **Recommendations**
- **Content-based**: Matching tags, category, price, name
- **Real-time calculation**: Computed on product detail page load
- **Non-persistent**: Not stored in database
- **Top 4 shown**: Filtered by relevance score

### **Security**
- **Authentication**: Django's built-in User + session
- **Authorization**: @login_required on sensitive views
- **Admin separate**: Staff redirected from user panel
- **Session management**: Browser cookies + server-side sessions


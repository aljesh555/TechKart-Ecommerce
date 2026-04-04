from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Category, Product, Cart, CartItem, Order, OrderItem


# ─── HELPERS ─────────────────────────────────────────────────────────────────

def get_cart_count(request):
    """Returns cart item count for the logged-in user (used in context)."""
    if request.user.is_authenticated and not request.user.is_staff:
        cart = Cart.objects.filter(user=request.user).first()
        if cart:
            return cart.get_item_count()
    return 0


def compute_match_score(source, candidate):
    score = 0
    src_tags  = {t.strip().lower() for t in source.tags.split(',')    if t.strip()} if source.tags   else set()
    cand_tags = {t.strip().lower() for t in candidate.tags.split(',') if t.strip()} if candidate.tags else set()
    if src_tags:
        score += (len(src_tags & cand_tags) / len(src_tags)) * 50
    if source.category_id == candidate.category_id:
        score += 20
    if source.price and float(source.price) > 0:
        diff = abs(float(source.price) - float(candidate.price)) / float(source.price)
        if diff <= 1.0:
            score += max(0, 20 * (1 - diff))
    common = {w for w in (set(source.name.lower().split()) & set(candidate.name.lower().split())) if len(w) > 2}
    if common:
        score += min(10, len(common) * 5)
    return round(min(score, 100))


# ─── HOME ────────────────────────────────────────────────────────────────────

def home(request):
    categories = Category.objects.all()[:6]
    products   = Product.objects.order_by('-created_at')[:8]
    return render(request, 'store/home.html', {
        'categories':  categories,
        'products':    products,
        'cart_count':  get_cart_count(request),
    })


# ─── CATEGORIES ──────────────────────────────────────────────────────────────

def category_list(request):
    categories = Category.objects.all()
    return render(request, 'store/category_list.html', {
        'categories': categories,
        'cart_count': get_cart_count(request),
    })


def category_products(request, id):
    category = get_object_or_404(Category, id=id)
    products = Product.objects.filter(category=category)
    return render(request, 'store/category_products.html', {
        'category':   category,
        'products':   products,
        'cart_count': get_cart_count(request),
    })


# ─── PRODUCTS ────────────────────────────────────────────────────────────────

def product_list(request):
    q        = request.GET.get('q', '').strip()
    products = Product.objects.all()
    if q:
        products = products.filter(
            Q(name__icontains=q) |
            Q(description__icontains=q) |
            Q(tags__icontains=q)
        )
    return render(request, 'store/product_list.html', {
        'products':   products,
        'query':      q,
        'cart_count': get_cart_count(request),
    })


def product_detail(request, product_id):
    product   = get_object_or_404(Product, id=product_id)
    tags_list = [t.strip() for t in product.tags.split(',')] if product.tags else []

    src_tags  = {t.strip().lower() for t in product.tags.split(',') if t.strip()} if product.tags else set()
    tag_query = Q()
    for tag in src_tags:
        tag_query |= Q(tags__icontains=tag)

    candidates = (
        Product.objects
        .filter(Q(category=product.category) | tag_query)
        .exclude(id=product.id)
        .distinct()
    )
    scored = sorted(
        [(c, compute_match_score(product, c)) for c in candidates],
        key=lambda x: x[1], reverse=True
    )[:4]

    return render(request, 'store/product_detail.html', {
        'product':              product,
        'tags_list':            tags_list,
        'recommended_products': scored,
        'cart_count':           get_cart_count(request),
    })


# ─── CART ────────────────────────────────────────────────────────────────────

@login_required(login_url='login')
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart, _ = Cart.objects.get_or_create(user=request.user)

    item, created = CartItem.objects.get_or_create(cart=cart, product=product)
    if not created:
        item.quantity += 1
        item.save()

    messages.success(request, f'"{product.name}" added to cart!')
    return redirect('product_detail', product_id=product_id)


@login_required(login_url='login')
def view_cart(request):
    cart, _ = Cart.objects.get_or_create(user=request.user)
    return render(request, 'store/cart.html', {
        'cart':       cart,
        'cart_count': get_cart_count(request),
    })


@login_required(login_url='login')
def update_cart(request, item_id):
    item   = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    action = request.POST.get('action')
    if action == 'increase':
        item.quantity += 1
        item.save()
    elif action == 'decrease':
        if item.quantity > 1:
            item.quantity -= 1
            item.save()
        else:
            item.delete()
    elif action == 'remove':
        item.delete()
    return redirect('view_cart')


@login_required(login_url='login')
def remove_from_cart(request, item_id):
    item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    item.delete()
    messages.success(request, 'Item removed from cart.')
    return redirect('view_cart')


# ─── CHECKOUT ────────────────────────────────────────────────────────────────

@login_required(login_url='login')
def checkout(request):
    """
    Checkout from CART — all cart items become an order.
    """
    cart = Cart.objects.filter(user=request.user).first()
    if not cart or cart.items.count() == 0:
        messages.error(request, 'Your cart is empty.')
        return redirect('view_cart')

    if request.method == 'POST':
        full_name = request.POST.get('full_name', '').strip()
        phone     = request.POST.get('phone', '').strip()
        address   = request.POST.get('address', '').strip()

        if not all([full_name, phone, address]):
            return render(request, 'store/checkout.html', {
                'cart':       cart,
                'cart_count': get_cart_count(request),
                'error':      'Please fill in all fields.',
            })

        # Create order
        order = Order.objects.create(
            user      = request.user,
            full_name = full_name,
            phone     = phone,
            address   = address,
            total     = cart.get_total(),
        )

        # Copy cart items → order items
        for item in cart.items.all():
            OrderItem.objects.create(
                order    = order,
                product  = item.product,
                quantity = item.quantity,
                price    = item.product.price,
            )

        # Clear the cart
        cart.items.all().delete()

        return redirect('order_success', order_id=order.id)

    return render(request, 'store/checkout.html', {
        'cart':       cart,
        'cart_count': get_cart_count(request),
    })


@login_required(login_url='login')
def buy_now_checkout(request, product_id):
    """
    Direct Buy Now — single product checkout, bypasses cart.
    """
    product = get_object_or_404(Product, id=product_id)

    if request.method == 'POST':
        full_name = request.POST.get('full_name', '').strip()
        phone     = request.POST.get('phone', '').strip()
        address   = request.POST.get('address', '').strip()

        if not all([full_name, phone, address]):
            return render(request, 'store/checkout_single.html', {
                'product':    product,
                'cart_count': get_cart_count(request),
                'error':      'Please fill in all fields.',
            })

        order = Order.objects.create(
            user      = request.user,
            full_name = full_name,
            phone     = phone,
            address   = address,
            total     = product.price,
        )
        OrderItem.objects.create(
            order    = order,
            product  = product,
            quantity = 1,
            price    = product.price,
        )

        return redirect('order_success', order_id=order.id)

    return render(request, 'store/checkout_single.html', {
        'product':    product,
        'cart_count': get_cart_count(request),
    })


@login_required(login_url='login')
def order_success(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, 'store/order_success.html', {
        'order':      order,
        'cart_count': get_cart_count(request),
    })


@login_required(login_url='login')
def order_history(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'store/order_history.html', {
        'orders':     orders,
        'cart_count': get_cart_count(request),
    })


# ─── AUTH ────────────────────────────────────────────────────────────────────

def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        email    = request.POST['email']
        password = request.POST['password']
        if User.objects.filter(username=username).exists():
            return render(request, 'store/register.html', {'error': 'Username already taken.'})
        User.objects.create_user(username=username, email=email, password=password)
        return redirect('login')
    return render(request, 'store/register.html')


def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user     = authenticate(request, username=username, password=password)
        if user is not None:
            if user.is_staff:
                return render(request, 'store/login.html', {'error': 'Admins must use the admin panel.'})
            login(request, user)
            return redirect('home')
        return render(request, 'store/login.html', {'error': 'Invalid username or password.'})
    return render(request, 'store/login.html')


def logout_view(request):
    logout(request)
    return redirect('home')
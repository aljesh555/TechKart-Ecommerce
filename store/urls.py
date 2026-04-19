from django.urls import path
from . import views

urlpatterns = [

    # ── CORE ──────────────────────────────────────────────────────────────────
    path('',
         views.HomeView.as_view(),
         name='home'),

    # ── CATEGORIES ────────────────────────────────────────────────────────────
    path('categories/',
         views.CategoryListView.as_view(),
         name='category_list'),

    path('category/<int:id>/',
         views.CategoryProductsView.as_view(),
         name='category_products'),

    # ── PRODUCTS ──────────────────────────────────────────────────────────────
    path('products/',
         views.ProductListView.as_view(),
         name='product_list'),

    path('product/<int:product_id>/',
         views.ProductDetailView.as_view(),
         name='product_detail'),

    # ── CART ──────────────────────────────────────────────────────────────────
    path('cart/',
         views.ViewCartView.as_view(),
         name='view_cart'),

    path('cart/add/<int:product_id>/',
         views.AddToCartView.as_view(),
         name='add_to_cart'),

    path('cart/update/<int:item_id>/',
         views.UpdateCartView.as_view(),
         name='update_cart'),

    path('cart/remove/<int:item_id>/',
         views.RemoveFromCartView.as_view(),
         name='remove_from_cart'),

    # ── CHECKOUT ──────────────────────────────────────────────────────────────
    path('checkout/',
         views.CheckoutView.as_view(),
         name='checkout'),

    path('buy/<int:product_id>/',
         views.BuyNowCheckoutView.as_view(),
         name='buy_now_checkout'),

    # ── ORDERS ────────────────────────────────────────────────────────────────
    path('order/success/<int:order_id>/',
         views.OrderSuccessView.as_view(),
         name='order_success'),

    path('orders/',
         views.OrderHistoryView.as_view(),
         name='order_history'),

    # ── AUTH ──────────────────────────────────────────────────────────────────
    path('register/',
         views.RegisterView.as_view(),
         name='register'),

    path('login/',
         views.LoginView.as_view(),
         name='login'),

    path('logout/',
         views.LogoutView.as_view(),
         name='logout'),

]
from django.urls import path
from . import views

urlpatterns = [
    # core
    path('',                                views.home,               name='home'),

    # categories
    path('categories/',                     views.category_list,      name='category_list'),
    path('category/<int:id>/',              views.category_products,  name='category_products'),

    # products
    path('products/',                       views.product_list,       name='product_list'),
    path('product/<int:product_id>/',       views.product_detail,     name='product_detail'),

    # cart
    path('cart/',                           views.view_cart,          name='view_cart'),
    path('cart/add/<int:product_id>/',      views.add_to_cart,        name='add_to_cart'),
    path('cart/update/<int:item_id>/',      views.update_cart,        name='update_cart'),
    path('cart/remove/<int:item_id>/',      views.remove_from_cart,   name='remove_from_cart'),

    # checkout
    path('checkout/',                       views.checkout,           name='checkout'),
    path('buy/<int:product_id>/',           views.buy_now_checkout,   name='buy_now_checkout'),

    # orders
    path('order/success/<int:order_id>/',   views.order_success,      name='order_success'),
    path('orders/',                         views.order_history,       name='order_history'),

    # auth
    path('register/',                       views.register,           name='register'),
    path('login/',                          views.login_view,         name='login'),
    path('logout/',                         views.logout_view,        name='logout'),
]
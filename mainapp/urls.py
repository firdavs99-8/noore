from django.urls import path
from . import views

urlpatterns = [
    # -----------------------------
    #  ASOSIY SAHIFALAR
    # -----------------------------
    path('', views.base_view, name='home'),
    path('shop/', views.shop_view, name='shop'),
    path('category/<slug:slug>/', views.category_view, name='category'),

    # -----------------------------
    #  MAHSULOT DETALLARI
    # -----------------------------
    path('product/<slug:slug>/', views.product_detail_view, name='product_detail'),

    # -----------------------------
    #  QIDIRUV
    # -----------------------------
path('search/', views.search_products, name='search'),


    # -----------------------------
    #  STATIK SAHIFALAR
    # -----------------------------
    path('about/', views.about_view, name='about'),
    path('contact/', views.contact_view, name='contact'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('profile/', views.profile_view, name='profile'),

    # -----------------------------
    #  SAVAT (CART) FUNKSIYALARI
    # -----------------------------
    path('cart/', views.cart_view, name='cart'),
    path('cart/add/', views.add_to_cart, name='add_to_cart'),
    path('cart/remove/<int:item_index>/', views.remove_from_cart, name='remove_from_cart'),
     path('ajax/search/', views.ajax_search, name='ajax_search'),


]

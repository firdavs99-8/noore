from django.views.generic.detail import SingleObjectMixin
from django.views.generic import View

from .models import Category, Cart, Customer


class CategoryDetailMixin(SingleObjectMixin):
    """
    Kategoriya sahifasida chap tomonda barcha kategoriyalarni
    va tanlangan kategoriyaga tegishli kiyim mahsulotlarini chiqaradi.
    """

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.all()

        # Agar kategoriya tanlangan bo‘lsa, shu kategoriyaga tegishli mahsulotlar
        category = self.get_object()
        if isinstance(category, Category):
            context['category_products'] = category.products.all() if hasattr(category, 'products') else []
        return context


class CartMixin(View):
    """
    Xaridor uchun avtomatik savat (cart) yaratadi.
    Agar foydalanuvchi tizimga kirmagan bo‘lsa — anonim savat yaratiladi.
    """

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            customer, _ = Customer.objects.get_or_create(user=request.user)
            cart, _ = Cart.objects.get_or_create(owner=customer, in_order=False)
        else:
            cart, _ = Cart.objects.get_or_create(for_anonymous_user=True)

        self.cart = cart
        return super().dispatch(request, *args, **kwargs)

from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.db.models import Q
from .models import Product, Category


def base_view(request):
    categories = Category.objects.filter(parent=None)
    latest_products = Product.objects.order_by('-created_at')[:8]
    top_viewed = Product.objects.order_by('-views_count')[:8]
    return render(request, 'base.html', {
        'categories': categories,
        'latest_products': latest_products,
        'top_viewed': top_viewed,
    })


def shop_view(request):
    categories = Category.objects.filter(parent=None)
    products = Product.objects.all()

    # Filtrlash
    category_id = request.GET.get('category')
    if category_id:
        products = products.filter(category_id=category_id)

    quality = request.GET.get('quality')
    if quality:
        products = products.filter(quality__iexact=quality)

    gender = request.GET.get('gender')
    if gender:
        products = products.filter(gender__iexact=gender)

    return render(request, 'shop.html', {
        'categories': categories,
        'products': products,
    })


def category_view(request, slug):
    category = get_object_or_404(Category, slug=slug)
    subcategories = Category.objects.filter(parent=category)
    products = Product.objects.filter(category__in=[category, *subcategories])
    categories = Category.objects.filter(parent=None)
    return render(request, 'category.html', {
        'categories': categories,
        'category': category,
        'products': products,
    })


def product_detail_view(request, slug):
    product = get_object_or_404(Product, slug=slug)
    product.views_count += 1
    product.save()

    categories = Category.objects.filter(parent=None)
    similar_products = Product.objects.filter(category=product.category).exclude(id=product.id)[:4]

    return render(request, 'product_detail.html', {
        'categories': categories,
        'product': product,
        'similar_products': similar_products,
    })


# --- Search views tuzatilgan ---
def search_products(request):
    query = request.GET.get('q', '')
    if query:
        products = Product.objects.filter(
            Q(title__icontains=query) | Q(description__icontains=query)
        )
    else:
        products = Product.objects.none()
    return render(request, 'search.html', {'products': products, 'query': query})


def ajax_search(request):
    if request.is_ajax():
        q = request.GET.get('q', '')
        products = Product.objects.filter(
            Q(title__icontains=q) | Q(description__icontains=q)
        )[:5]  # maksimal 5 ta natija
        results = []
        for product in products:
            results.append({
                'id': product.id,
                'title': product.title,
            })
        return JsonResponse(results, safe=False)


def about_view(request):
    categories = Category.objects.filter(parent=None)
    return render(request, 'about.html', {'categories': categories})


def contact_view(request):
    categories = Category.objects.filter(parent=None)
    return render(request, 'contact.html', {'categories': categories})


def login_view(request):
    categories = Category.objects.filter(parent=None)
    return render(request, 'login.html', {'categories': categories})


def register_view(request):
    categories = Category.objects.filter(parent=None)
    return render(request, 'register.html', {'categories': categories})


def profile_view(request):
    categories = Category.objects.filter(parent=None)
    return render(request, 'profile.html', {'categories': categories})


# --- Cart view ---
def cart_view(request):
    categories = Category.objects.filter(parent=None)
    cart = request.session.get('cart', [])

    cart_items = []
    total = 0
    total_products = 0

    for item in cart:
        try:
            product = Product.objects.get(id=item.get('product_id'))
            qty = int(item.get('qty', 1))
            cart_items.append({
                'product': product,
                'qty': qty,
                'total': product.price * qty,
            })
            total += product.price * qty
            total_products += qty
        except Product.DoesNotExist:
            continue

    return render(request, 'cart.html', {
        'categories': categories,
        'cart': cart_items,
        'total': total,
        'total_products': total_products,
    })


# --- Checkout view ---
def checkout_view(request):
    categories = Category.objects.filter(parent=None)
    cart = request.session.get('cart', [])

    if not cart:
        return render(request, 'checkout.html', {
            'categories': categories,
            'message': 'Savat bo‘sh, buyurtma berish mumkin emas.'
        })

    cart_items = []
    total = 0
    for item in cart:
        try:
            product = Product.objects.get(id=item.get('product_id'))
            qty = int(item.get('qty', 1))
            cart_items.append({
                'product': product,
                'qty': qty,
                'total': product.price * qty,
            })
            total += product.price * qty
        except Product.DoesNotExist:
            continue

    return render(request, 'checkout.html', {
        'categories': categories,
        'cart': cart_items,
        'total': total,
    })


def add_to_cart(request):
    if request.method == "POST":
        product_id = int(request.POST.get('product_id'))
        qty = int(request.POST.get('qty', 1))
        cart = request.session.get('cart', [])

        for item in cart:
            if item['product_id'] == product_id:
                item['qty'] += qty
                break
        else:
            cart.append({'product_id': product_id, 'qty': qty})

        request.session['cart'] = cart
        return JsonResponse({'success': True, 'cart_count': sum(item['qty'] for item in cart)})

    return JsonResponse({'success': False})


def remove_from_cart(request, item_index):
    cart = request.session.get('cart', [])
    try:
        cart.pop(int(item_index))
        request.session['cart'] = cart
        return JsonResponse({'success': True, 'cart_count': sum(item['qty'] for item in cart)})
    except IndexError:
        return JsonResponse({'success': False})

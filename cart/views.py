from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_POST

from products.models import Product
from .models import CartItem
from .cart_utils import get_or_create_cart


def cart_detail(request):
    cart = get_or_create_cart(request)
    return render(request, 'cart/cart.html', {'cart': cart})


@require_POST
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id, is_active=True)
    cart = get_or_create_cart(request)

    try:
        quantity = int(request.POST.get('quantity', 1))
    except (TypeError, ValueError):
        quantity = 1
    quantity = max(1, quantity)

    if product.stock < quantity:
        messages.error(request, f'Sorry, only {product.stock} units of {product.name} are in stock.')
        return redirect(request.META.get('HTTP_REFERER', 'products:shop'))

    cart_item, created = CartItem.objects.get_or_create(cart=cart, product=product, defaults={'quantity': quantity})
    if not created:
        new_quantity = cart_item.quantity + quantity
        if new_quantity > product.stock:
            new_quantity = product.stock
        cart_item.quantity = new_quantity
        cart_item.save()

    messages.success(request, f'{product.name} added to your cart.')

    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return JsonResponse({'success': True, 'cart_total_items': cart.total_items})

    return redirect(request.META.get('HTTP_REFERER', 'cart:cart_detail'))


@require_POST
def update_cart(request, item_id):
    cart = get_or_create_cart(request)
    cart_item = get_object_or_404(CartItem, id=item_id, cart=cart)

    try:
        quantity = int(request.POST.get('quantity', 1))
    except (TypeError, ValueError):
        quantity = 1

    if quantity <= 0:
        cart_item.delete()
        messages.info(request, 'Item removed from cart.')
    else:
        if quantity > cart_item.product.stock:
            quantity = cart_item.product.stock
            messages.warning(request, f'Only {quantity} units available. Quantity adjusted.')
        cart_item.quantity = quantity
        cart_item.save()
        messages.success(request, 'Cart updated.')

    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return JsonResponse({
            'success': True,
            'item_total': float(cart_item.total_price) if quantity > 0 else 0,
            'cart_subtotal': float(cart.subtotal),
            'cart_total_items': cart.total_items,
        })

    return redirect('cart:cart_detail')


@require_POST
def remove_from_cart(request, item_id):
    cart = get_or_create_cart(request)
    cart_item = get_object_or_404(CartItem, id=item_id, cart=cart)
    product_name = cart_item.product.name
    cart_item.delete()
    messages.info(request, f'{product_name} removed from cart.')

    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return JsonResponse({'success': True, 'cart_subtotal': float(cart.subtotal), 'cart_total_items': cart.total_items})

    return redirect('cart:cart_detail')

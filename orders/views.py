from decimal import Decimal
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from django.db import transaction

from cart.cart_utils import get_or_create_cart
from .models import Order, OrderItem, Coupon, OrderStatusHistory
from .forms import CheckoutForm

SHIPPING_COST = Decimal('5.00')
FREE_SHIPPING_THRESHOLD = Decimal('100.00')


@login_required
def checkout(request):
    cart = get_or_create_cart(request)

    if not cart.items.exists():
        messages.warning(request, 'Your cart is empty. Add some products before checking out.')
        return redirect('products:shop')

    subtotal = cart.subtotal
    shipping_cost = Decimal('0.00') if subtotal >= FREE_SHIPPING_THRESHOLD else SHIPPING_COST
    discount_amount = Decimal('0.00')
    applied_coupon = None

    if request.method == 'POST':
        form = CheckoutForm(request.POST)

        coupon_code = request.POST.get('coupon_code', '').strip()
        if coupon_code:
            try:
                coupon = Coupon.objects.get(code__iexact=coupon_code)
                if coupon.is_valid() and subtotal >= coupon.minimum_order_amount:
                    applied_coupon = coupon
                    discount_amount = coupon.calculate_discount(subtotal)
                else:
                    messages.warning(request, 'This coupon is invalid, expired, or the order does not meet the minimum amount.')
            except Coupon.DoesNotExist:
                messages.warning(request, 'Coupon code not found.')

        if form.is_valid():
            for item in cart.items.select_related('product'):
                if item.quantity > item.product.stock:
                    messages.error(request, f'{item.product.name} only has {item.product.stock} units left in stock.')
                    return redirect('cart:cart_detail')

            with transaction.atomic():
                order = form.save(commit=False)
                order.user = request.user
                order.subtotal = subtotal
                order.discount_amount = discount_amount
                order.shipping_cost = shipping_cost
                order.total = subtotal - discount_amount + shipping_cost
                order.coupon = applied_coupon
                order.save()

                for item in cart.items.select_related('product'):
                    OrderItem.objects.create(
                        order=order,
                        product=item.product,
                        product_name=item.product.name,
                        price=item.product.current_price,
                        quantity=item.quantity,
                    )
                    item.product.stock -= item.quantity
                    item.product.save()

                if applied_coupon:
                    applied_coupon.times_used += 1
                    applied_coupon.save()

                OrderStatusHistory.objects.create(order=order, status='pending', note='Order placed by customer.')

                cart.items.all().delete()

            if order.payment_method == 'cod':
                order.status = 'processing'
                order.save()
                OrderStatusHistory.objects.create(order=order, status='processing', note='Cash on delivery order confirmed.')
                messages.success(request, 'Your order has been placed successfully!')
                return redirect('orders:order_success', order_number=order.order_number)
            else:
                return redirect('payments:process', order_number=order.order_number)
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = CheckoutForm(initial={
            'full_name': request.user.get_full_name() or request.user.username,
            'email': request.user.email,
            'address': request.user.profile.address,
            'city': request.user.profile.city,
            'state': request.user.profile.state,
            'postal_code': request.user.profile.postal_code,
            'country': request.user.profile.country,
            'phone': request.user.profile.phone,
        })

    context = {
        'cart': cart,
        'form': form,
        'subtotal': subtotal,
        'shipping_cost': shipping_cost,
        'discount_amount': discount_amount,
        'total': subtotal - discount_amount + shipping_cost,
    }
    return render(request, 'orders/checkout.html', context)


@login_required
def order_success(request, order_number):
    order = get_object_or_404(Order, order_number=order_number, user=request.user)
    return render(request, 'orders/order_success.html', {'order': order})


@login_required
def order_history(request):
    orders = Order.objects.filter(user=request.user)
    return render(request, 'orders/order_history.html', {'orders': orders})


@login_required
def order_detail(request, order_number):
    order = get_object_or_404(Order, order_number=order_number, user=request.user)
    return render(request, 'orders/order_detail.html', {'order': order})


@login_required
def track_order(request, order_number):
    order = get_object_or_404(Order, order_number=order_number, user=request.user)
    history = order.status_history.all()
    return render(request, 'orders/track_order.html', {'order': order, 'history': history})

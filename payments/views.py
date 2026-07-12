from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from orders.models import Order, OrderStatusHistory
from .models import Payment
from .forms import DummyCardPaymentForm


@login_required
def process_payment(request, order_number):
    """Simulates a payment gateway (no real transactions occur)."""
    order = get_object_or_404(Order, order_number=order_number, user=request.user)

    if hasattr(order, 'payment') and order.payment.status == 'success':
        return redirect('orders:order_success', order_number=order.order_number)

    if order.payment_method == 'card':
        if request.method == 'POST':
            form = DummyCardPaymentForm(request.POST)
            if form.is_valid():
                payment, _ = Payment.objects.update_or_create(
                    order=order,
                    defaults={
                        'amount': order.total,
                        'method': 'card',
                        'status': 'success',
                        'card_last4': form.cleaned_data['card_number'][-4:],
                    }
                )
                order.status = 'processing'
                order.save()
                OrderStatusHistory.objects.create(order=order, status='processing', note='Payment received (dummy gateway).')
                messages.success(request, 'Payment successful! Your order is confirmed.')
                return redirect('orders:order_success', order_number=order.order_number)
            else:
                messages.error(request, 'Please correct the errors in your payment details.')
        else:
            form = DummyCardPaymentForm()

        return render(request, 'payments/card_payment.html', {'order': order, 'form': form})

    else:
        # Digital wallet - one-click dummy confirmation
        if request.method == 'POST':
            payment, _ = Payment.objects.update_or_create(
                order=order,
                defaults={'amount': order.total, 'method': 'wallet', 'status': 'success'}
            )
            order.status = 'processing'
            order.save()
            OrderStatusHistory.objects.create(order=order, status='processing', note='Wallet payment received (dummy gateway).')
            messages.success(request, 'Payment successful! Your order is confirmed.')
            return redirect('orders:order_success', order_number=order.order_number)

        return render(request, 'payments/wallet_payment.html', {'order': order})

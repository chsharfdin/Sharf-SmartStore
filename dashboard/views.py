from django.shortcuts import render, redirect
from django.contrib.auth.decorators import user_passes_test
from django.db.models import Sum, Count, F
from django.utils import timezone
from datetime import timedelta

from orders.models import Order, OrderItem
from products.models import Product, Category
from django.contrib.auth.models import User
from store.models import ContactMessage


def staff_check(user):
    return user.is_active and user.is_staff


@user_passes_test(staff_check, login_url='accounts:login')
def admin_dashboard(request):
    today = timezone.now().date()
    last_30_days = today - timedelta(days=30)

    total_sales = Order.objects.exclude(status='cancelled').aggregate(total=Sum('total'))['total'] or 0
    total_orders = Order.objects.count()
    total_customers = User.objects.filter(is_staff=False).count()
    total_products = Product.objects.count()

    pending_orders = Order.objects.filter(status='pending').count()
    processing_orders = Order.objects.filter(status='processing').count()

    low_stock_products = Product.objects.filter(stock__lte=5, stock__gt=0, is_active=True)
    out_of_stock_products = Product.objects.filter(stock=0, is_active=True)

    recent_orders = Order.objects.all().order_by('-created_at')[:10]

    top_products = (
        OrderItem.objects.values('product_name')
        .annotate(total_sold=Sum('quantity'), revenue=Sum(F('price') * F('quantity')))
        .order_by('-total_sold')[:5]
    )

    sales_last_30_days = (
        Order.objects.filter(created_at__date__gte=last_30_days)
        .exclude(status='cancelled')
        .aggregate(total=Sum('total'), count=Count('id'))
    )

    orders_by_status = Order.objects.values('status').annotate(count=Count('id')).order_by('status')

    unread_messages = ContactMessage.objects.filter(is_read=False).count()

    context = {
        'total_sales': total_sales,
        'total_orders': total_orders,
        'total_customers': total_customers,
        'total_products': total_products,
        'pending_orders': pending_orders,
        'processing_orders': processing_orders,
        'low_stock_products': low_stock_products,
        'out_of_stock_products': out_of_stock_products,
        'recent_orders': recent_orders,
        'top_products': top_products,
        'sales_last_30_days': sales_last_30_days,
        'orders_by_status': orders_by_status,
        'total_categories': Category.objects.count(),
        'unread_messages': unread_messages,
    }
    return render(request, 'dashboard/dashboard.html', context)

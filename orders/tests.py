from decimal import Decimal
from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from products.models import Category, Product
from cart.models import Cart, CartItem
from .models import Order, Coupon


class CheckoutTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username='buyer', password='testpass123', email='buyer@example.com')
        self.client.login(username='buyer', password='testpass123')
        self.category = Category.objects.create(name='Home')
        self.product = Product.objects.create(name='Lamp', category=self.category, description='desc', price=Decimal('49.99'), stock=10)

    def test_checkout_creates_order_cod(self):
        self.client.post(reverse('cart:add_to_cart', args=[self.product.id]), {'quantity': 2})
        response = self.client.post(reverse('orders:checkout'), {
            'full_name': 'Buyer One', 'email': 'buyer@example.com', 'phone': '12345',
            'address': '123 Street', 'city': 'City', 'state': 'State', 'postal_code': '00000',
            'country': 'Country', 'payment_method': 'cod', 'notes': ''
        })
        self.assertEqual(Order.objects.count(), 1)
        order = Order.objects.first()
        self.assertEqual(order.status, 'processing')

    def test_stock_reduced_after_order(self):
        self.client.post(reverse('cart:add_to_cart', args=[self.product.id]), {'quantity': 3})
        self.client.post(reverse('orders:checkout'), {
            'full_name': 'Buyer One', 'email': 'buyer@example.com', 'phone': '12345',
            'address': '123 Street', 'city': 'City', 'state': 'State', 'postal_code': '00000',
            'country': 'Country', 'payment_method': 'cod', 'notes': ''
        })
        self.product.refresh_from_db()
        self.assertEqual(self.product.stock, 7)

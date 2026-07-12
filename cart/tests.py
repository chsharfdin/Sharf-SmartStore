from django.test import TestCase, Client
from django.urls import reverse
from products.models import Category, Product
from .models import Cart, CartItem


class CartTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.category = Category.objects.create(name='Gadgets')
        self.product = Product.objects.create(
            name='Wireless Mouse', category=self.category, description='desc', price=19.99, stock=20
        )

    def test_add_to_cart_creates_session_cart(self):
        response = self.client.post(reverse('cart:add_to_cart', args=[self.product.id]), {'quantity': 2})
        self.assertEqual(response.status_code, 302)
        self.assertEqual(CartItem.objects.count(), 1)
        self.assertEqual(CartItem.objects.first().quantity, 2)

    def test_cart_page_loads(self):
        response = self.client.get(reverse('cart:cart_detail'))
        self.assertEqual(response.status_code, 200)

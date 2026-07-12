from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from .models import Category, Brand, Product


class ProductModelTests(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name='Electronics')
        self.brand = Brand.objects.create(name='TestBrand')
        self.product = Product.objects.create(
            name='Test Phone', category=self.category, brand=self.brand,
            description='A great phone', price=299.99, stock=10
        )

    def test_product_slug_generated(self):
        self.assertEqual(self.product.slug, 'test-phone')

    def test_product_current_price_without_discount(self):
        self.assertEqual(self.product.current_price, 299.99)

    def test_product_current_price_with_discount(self):
        self.product.discount_price = 249.99
        self.product.save()
        self.assertEqual(self.product.current_price, 249.99)

    def test_is_in_stock(self):
        self.assertTrue(self.product.is_in_stock)


class ShopViewTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.category = Category.objects.create(name='Books')
        Product.objects.create(name='Novel', category=self.category, description='desc', price=9.99, stock=5)

    def test_shop_page_status_code(self):
        response = self.client.get(reverse('products:shop'))
        self.assertEqual(response.status_code, 200)

    def test_shop_search(self):
        response = self.client.get(reverse('products:shop'), {'q': 'Novel'})
        self.assertContains(response, 'Novel')

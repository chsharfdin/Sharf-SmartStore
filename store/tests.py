from django.test import TestCase, Client
from django.urls import reverse
from .models import ContactMessage


class StorePageTests(TestCase):
    def setUp(self):
        self.client = Client()

    def test_home_page_loads(self):
        response = self.client.get(reverse('store:home'))
        self.assertEqual(response.status_code, 200)

    def test_about_page_loads(self):
        response = self.client.get(reverse('store:about'))
        self.assertEqual(response.status_code, 200)

    def test_contact_form_submission(self):
        response = self.client.post(reverse('store:contact'), {
            'name': 'Test User', 'email': 'test@example.com',
            'subject': 'Hello', 'message': 'This is a test message.'
        })
        self.assertTrue(ContactMessage.objects.filter(email='test@example.com').exists())

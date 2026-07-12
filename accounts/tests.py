from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from .models import Profile


class ProfileSignalTests(TestCase):
    def test_profile_created_on_user_creation(self):
        user = User.objects.create_user(username='john', password='testpass123')
        self.assertTrue(Profile.objects.filter(user=user).exists())


class AuthViewTests(TestCase):
    def setUp(self):
        self.client = Client()

    def test_register_page_loads(self):
        response = self.client.get(reverse('accounts:register'))
        self.assertEqual(response.status_code, 200)

    def test_login_page_loads(self):
        response = self.client.get(reverse('accounts:login'))
        self.assertEqual(response.status_code, 200)

    def test_user_can_register(self):
        response = self.client.post(reverse('accounts:register'), {
            'first_name': 'Jane', 'last_name': 'Doe', 'username': 'janedoe',
            'email': 'jane@example.com', 'password1': 'ComplexPass123!', 'password2': 'ComplexPass123!'
        })
        self.assertTrue(User.objects.filter(username='janedoe').exists())

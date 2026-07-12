from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User


class DashboardAccessTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.staff_user = User.objects.create_user(username='staffuser', password='testpass123', is_staff=True)
        self.normal_user = User.objects.create_user(username='normaluser', password='testpass123')

    def test_staff_can_access_dashboard(self):
        self.client.login(username='staffuser', password='testpass123')
        response = self.client.get(reverse('dashboard:admin_dashboard'))
        self.assertEqual(response.status_code, 200)

    def test_normal_user_redirected_from_dashboard(self):
        self.client.login(username='normaluser', password='testpass123')
        response = self.client.get(reverse('dashboard:admin_dashboard'))
        self.assertEqual(response.status_code, 302)

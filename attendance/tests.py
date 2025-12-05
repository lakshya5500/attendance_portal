from django.test import TestCase, Client
from django.contrib.auth.models import User
from django.urls import reverse


class LogoutTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.username = 'testuser'
        self.password = 'testpass123'
        self.user = User.objects.create_user(username=self.username, password=self.password)

    def test_logout_post(self):
        # Log the user in
        logged_in = self.client.login(username=self.username, password=self.password)
        self.assertTrue(logged_in)

        # Post to logout URL
        response = self.client.post(reverse('logout'))

        # After logout, the user should be redirected to login page
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, reverse('login'))

    def test_logout_get_allowed(self):
        # If a GET request is performed, ensure logout still works (custom view allows it)
        self.client.login(username=self.username, password=self.password)
        response = self.client.get(reverse('logout'))
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, reverse('login'))


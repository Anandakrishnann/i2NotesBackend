from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework import status
from .models import User

# Create your tests here.

class UserAuthTests(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_register_and_token(self):
        resp = self.client.post(reverse('register'), {
            "user_email": "t@t.com",
            "password": "StrongPass123",
            "user_name": "Tester"
        }, format='json')
        self.assertEqual(resp.status_code, status.HTTP_201_CREATED)
        token_resp = self.client.post(reverse('token_obtain_pair'), {
            "user_email": "t@t.com",
            "password": "StrongPass123"
        }, format='json')
        self.assertEqual(token_resp.status_code, status.HTTP_200_OK)
        self.assertIn("access", token_resp.data)
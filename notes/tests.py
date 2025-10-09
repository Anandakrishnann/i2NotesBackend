from django.test import TestCase
from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from django.urls import reverse
from users.models import User
from .models import Note

# Create your tests here.

class NoteTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(user_email="u@u.com", password="Pass12345")
        self.client = APIClient()
        token = self.client.post(reverse('token_obtain_pair'), {"user_email":"u@u.com","password":"Pass12345"}, format='json').data['access']
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {token}")

    def test_create_note(self):
        resp = self.client.post('/api/notes/', {"note_title":"A","note_content":"C"}, format='json')
        self.assertEqual(resp.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Note.objects.count(), 1)
        self.assertEqual(Note.objects.first().owner, self.user)

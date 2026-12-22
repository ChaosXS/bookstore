from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Book


class BookAPITests(APITestCase):
    def test_create(self):
        response = self.client.post(reverse("book-list"), {"title": "Livro teste", "author": "Autora teste"}, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Book.objects.count(), 1)
        self.assertEqual(response.data["title"], "Livro teste")
        self.assertIn("created_at", response.data)

    def test_list_and_detail(self):
        book = Book.objects.create(title="Livro teste", author="Autora teste")
        response = self.client.get(reverse("book-list"))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data[0]["id"], book.pk)
        response = self.client.get(reverse("book-detail", args=[book.pk]))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["author"], "Autora teste")

    def test_update_and_partial_update(self):
        book = Book.objects.create(title="Antes", author="Autora teste")
        url = reverse("book-detail", args=[book.pk])
        response = self.client.put(url, {"title": "Depois", "author": "Autora nova"}, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        response = self.client.patch(url, {"title": "Final"}, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        book.refresh_from_db()
        self.assertEqual((book.title, book.author), ("Final", "Autora nova"))

    def test_delete(self):
        book = Book.objects.create(title="Livro teste", author="Autora teste")
        url = reverse("book-detail", args=[book.pk])
        self.assertEqual(self.client.delete(url).status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Book.objects.filter(pk=book.pk).exists())
        self.assertEqual(self.client.get(url).status_code, status.HTTP_404_NOT_FOUND)

    def test_invalid_data(self):
        for payload in ({}, {"title": "", "author": "Autora"}, {"title": "x" * 201, "author": "Autora"}, {"title": "Livro", "author": "x" * 101}):
            with self.subTest(payload=payload):
                response = self.client.post(reverse("book-list"), payload, format="json")
                self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(Book.objects.count(), 0)

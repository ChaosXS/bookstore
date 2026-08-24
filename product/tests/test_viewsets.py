import json
from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from product.models import Category, Product

class TestCategoryViewSet(APITestCase):
    def setUp(self):
        self.category = Category.objects.create(
            title="Tecnologia",
            slug="tecnologia",
            description="Livros de TI",
            active=True
        )

    def test_get_all_categories(self):
        response = self.client.get(reverse("category-list"))
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_create_category(self):
        data = {"title": "Ficção", "slug": "ficcao", "active": True}
        response = self.client.post(reverse("category-list"), data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

class TestProductViewSet(APITestCase):
    def setUp(self):
        self.category = Category.objects.create(title="TI", slug="ti")
        self.product = Product.objects.create(
            title="Django", description="Curso", price=100, active=True
        )

    def test_get_all_products(self):
        response = self.client.get(reverse("product-list"))
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_create_product(self):
        data = {
            "title": "Python para Iniciantes",
            "price": 80,
            "active": True,
            "categories_id": [self.category.id]
        }
        response = self.client.post(reverse("product-list"), data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        
from django.test import TestCase
from product.models import Category, Product
from product.serializers import CategorySerializer, ProductSerializer

class TestSerializers(TestCase):
    def setUp(self):
        self.category = Category.objects.create(
            title="Tecnologia",
            slug="tecnologia",
            description="Livros de TI",
            active=True
        )
        self.product_data = {
            "title": "Aprenda Django DRF",
            "description": "Livro completo sobre DRF",
            "price": 100,
            "active": True,
            "categories_id": [self.category.id]
        }

    def test_category_serializer_valid_data(self):
        serializer = CategorySerializer(data={"title": "Ficção", "slug": "ficcao"})
        self.assertTrue(serializer.is_valid())

    def test_product_serializer_valid_data(self):
        serializer = ProductSerializer(data=self.product_data)
        self.assertTrue(serializer.is_valid())

    def test_product_serializer_missing_mandatory_field(self):
        invalid_data = self.product_data.copy()
        invalid_data.pop("title")
        serializer = ProductSerializer(data=invalid_data)
        self.assertFalse(serializer.is_valid())
        self.assertIn("title", serializer.errors)

    def test_product_serializer_nested_category_representation(self):
        product = Product.objects.create(
            title="Python Avançado",
            description="Curso de Python",
            price=150,
            active=True
        )
        product.categories.add(self.category)
        serializer = ProductSerializer(product)
        
        self.assertEqual(serializer.data["title"], "Python Avançado")
        self.assertEqual(len(serializer.data["categories"]), 1)
        self.assertEqual(serializer.data["categories"][0]["title"], "Tecnologia")
        
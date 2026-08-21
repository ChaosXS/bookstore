from rest_framework import serializers
from order.models import Order
from product.serializers import ProductSerializer
from product.models import Product

class OrderSerializer(serializers.ModelSerializer):
    product = ProductSerializer(many=True, read_only=True)
    product_id = serializers.PrimaryKeyRelatedField(
        queryset=Product.objects.all(),
        write_only=True,
        many=True,
        source='product'
    )

    class Meta:
        model = Order
        fields = ['id', 'product', 'product_id', 'user']
        
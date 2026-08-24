from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from product.views import CategoryViewSet, ProductViewSet
from order.views import OrderViewSet

router = DefaultRouter()
router.register(r'category', CategoryViewSet, basename='category')
router.register(r'product', ProductViewSet, basename='product')
router.register(r'order', OrderViewSet, basename='order')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/', include(router.urls)),
]

from django.contrib import admin
from django.urls import path, include
from rest_framework import routers

from apps.books.views import BookViewSet
from apps.orders.views import OrderViewSet

router = routers.DefaultRouter()
router.register(r'books', BookViewSet, basename='books')
router.register(r'orders', OrderViewSet, basename='orders')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('api/auth/', include('apps.users.urls')),
]
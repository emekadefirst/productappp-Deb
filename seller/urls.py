from django.urls import path
from .views import index, detail, purchase

urlpatterns = [
    path('', index, name='product-list'),
    path('<int:id>', detail, name='product-detail'),
    path('paynow', purchase, name="payment")
]
from django.urls import path
from .views import category_detail, product_list, product_detail, category_list, status_list, fastprint

urlpatterns = [
    path('category', category_list),
    path('category/<int:id>', category_detail),
    path('product', product_list),
    path('product/<int:id>', product_detail),
    path('status', status_list),
    path('fastprint', fastprint),
]

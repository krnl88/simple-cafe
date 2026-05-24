from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('menu/', views.menu, name='menu'),
    path('order/', views.order, name='order'),
    path('contact/', views.contact, name='contact'),
    path("add-to-order/<int:item_id>/", views.add_to_order, name="add_to_order"),
    path("delete-from-order/<int:item_id>/", views.delete_from_order, name="delete_from_order"),
]
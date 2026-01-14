from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('orders/', views.orders_view, name='orders'),
    path('billing/', views.billing_view, name='billing'),
    path('kitchen/', views.kitchen_view, name='kitchen'),
    path('inventory/', views.inventory_view, name='inventory'),
    path('employees/', views.employees_view, name='employees'),
    path('customers/', views.customers_view, name='customers'),
    path('reports/', views.reports_view, name='reports'),
]

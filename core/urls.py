from django.urls import path
from . import views

urlpatterns = [

    # Employee Management
    path('employees/', views.employee_list, name='employee_list'),
    path('employees/add/', views.employee_add, name='employee_add'),
    path('employees/edit/<int:employee_id>/', views.employee_edit, name='employee_edit'),
    path('employees/delete/<int:employee_id>/', views.employee_delete, name='employee_delete'),

    # Raw Material Management
    path('materials/', views.material_list, name='material_list'),
    path('materials/add/', views.material_add, name='material_add'),
    path('materials/edit/<int:material_id>/', views.material_edit, name='material_edit'),
    path('materials/delete/<int:material_id>/', views.material_delete, name='material_delete'),

    # Production Management
    path('production/', views.production_list, name='production_list'),
    path('production/add/', views.production_add, name='production_add'),
    path('production/edit/<int:production_id>/', views.production_edit, name='production_edit'),
    path('production/delete/<int:production_id>/', views.production_delete, name='production_delete'),

    # Inventory Analytics
    path('inventory-analytics/', views.inventory_analytics, name='inventory_analytics'),

    # Inventory Management
    path('inventory/', views.inventory_list, name='inventory_list'),
    path('inventory/add/', views.inventory_add, name='inventory_add'),
    path('inventory/movement/add/', views.inventory_movement_add, name='inventory_movement_add'),

    # Customer Order Management
    path('orders/', views.customer_order_list, name='customer_order_list'),
    path('orders/add/', views.customer_order_add, name='customer_order_add'),
    path('orders/<int:order_id>/', views.customer_order_detail, name='customer_order_detail'),
    path('orders/<int:order_id>/items/add/', views.order_item_add, name='order_item_add'),
    path('orders/<int:order_id>/edit/', views.customer_order_edit, name='customer_order_edit'),
    path('orders/<int:order_id>/delete/', views.customer_order_delete, name='customer_order_delete'),

    # Reports & Analytics
    path('reports/', views.reports_dashboard, name='reports_dashboard'),

]
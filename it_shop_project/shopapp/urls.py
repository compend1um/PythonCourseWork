from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),

    # Справочники
    path('categories/', views.categories, name='categories'),
    path('categories/create/', views.create_category, name='create_category'),
    path('categories/edit/<int:id>/', views.edit_category, name='edit_category'),
    path('categories/delete/<int:id>/', views.delete_category, name='delete_category'),

    path('suppliers/', views.suppliers, name='suppliers'),
    path('suppliers/create/', views.create_supplier, name='create_supplier'),
    path('suppliers/edit/<int:id>/', views.edit_supplier, name='edit_supplier'),
    path('suppliers/delete/<int:id>/', views.delete_supplier, name='delete_supplier'),

    path('positions/', views.positions, name='positions'),
    path('positions/create/', views.create_position, name='create_position'),
    path('positions/edit/<int:id>/', views.edit_position, name='edit_position'),
    path('positions/delete/<int:id>/', views.delete_position, name='delete_position'),

    # Покупатели
    path('customers/', views.customers, name='customers'),
    path('customers/create/', views.create_customer, name='create_customer'),
    path('customers/edit/<int:id>/', views.edit_customer, name='edit_customer'),
    path('customers/delete/<int:id>/', views.delete_customer, name='delete_customer'),

    # Сотрудники
    path('employees/', views.employees, name='employees'),
    path('employees/create/', views.create_employee, name='create_employee'),
    path('employees/edit/<int:id>/', views.edit_employee, name='edit_employee'),
    path('employees/delete/<int:id>/', views.delete_employee, name='delete_employee'),

    # Товары
    path('products/', views.products, name='products'),
    path('products/create/', views.create_product, name='create_product'),
    path('products/edit/<int:id>/', views.edit_product, name='edit_product'),
    path('products/delete/<int:id>/', views.delete_product, name='delete_product'),

    # Доставка
    path('deliveries/', views.deliveries, name='deliveries'),
    path('deliveries/create/', views.create_delivery, name='create_delivery'),
    path('deliveries/edit/<int:id>/', views.edit_delivery, name='edit_delivery'),
    path('deliveries/delete/<int:id>/', views.delete_delivery, name='delete_delivery'),

    # Заказы
    path('orders/', views.orders, name='orders'),
    path('orders/create/', views.create_order, name='create_order'),
    path('orders/edit/<int:id>/', views.edit_order, name='edit_order'),
    path('orders/delete/<int:id>/', views.delete_order, name='delete_order'),

    # Возвраты
    path('returns/', views.returns, name='returns'),
    path('returns/create/', views.create_return, name='create_return'),
    path('returns/edit/<int:id>/', views.edit_return, name='edit_return'),
    path('returns/delete/<int:id>/', views.delete_return, name='delete_return'),

    # Аналитика, фильтрация, сортировка и экспорт (Требования 2 и 3)
    path('analytics/', views.analytics, name='analytics'),
    path('analytics/export/', views.export_orders_csv, name='export_orders_csv'),
]
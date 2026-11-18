from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('customers/', views.customer_list, name='customer_list'),

    path('customers/add/', views.add_customer, name='add_customer'),

    path(
        'customers/edit/<int:customer_id>/',
        views.edit_customer,
        name='edit_customer'
    ),

    path(
        'customers/delete/<int:customer_id>/',
        views.delete_customer,
        name='delete_customer'
    ),

    path(
        'insights/',
        views.customer_insights,
        name='customer_insights'
    ),

    path('reports/', views.reports, name='reports'),

path('reports/export/', views.export_customers_csv, name='export_customers_csv'),

path('reports/', views.reports, name='reports'),
path('reports/export/', views.export_customers_csv, name='export_customers_csv'),

]
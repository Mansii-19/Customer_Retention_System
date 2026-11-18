
from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from customers.forms import StaffAuthenticationForm

from customers.forms import StaffAuthenticationForm


urlpatterns = [
    # Django Admin
    path('admin/', admin.site.urls),

    # Admin/Staff Login
    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='customers/login.html',
            authentication_form=StaffAuthenticationForm
        ),
        name='login'
    ),

    # Logout
    path(
        'logout/',
        auth_views.LogoutView.as_view(),
        name='logout'
    ),

    # Customer Retention System Pages
    path('', include('customers.urls')),
]


from django import forms
from .models import Customer
from django.contrib.auth.forms import AuthenticationForm
from django.core.exceptions import ValidationError


class CustomerForm(forms.ModelForm):

    class Meta:
        model = Customer

        fields = [
            'customerID',
            'gender',
            'SeniorCitizen',
            'Partner',
            'Dependents',
            'tenure',
            'PhoneService',
            'MultipleLines',
            'InternetService',
            'OnlineSecurity',
            'OnlineBackup',
            'DeviceProtection',
            'TechSupport',
            'StreamingTV',
            'StreamingMovies',
            'Contract',
            'PaperlessBilling',
            'PaymentMethod',
            'MonthlyCharges',
            'TotalCharges',
            'Churn',
        ]

        widgets = {
            'customerID': forms.TextInput(attrs={'class': 'form-input'}),
            'gender': forms.Select(
                choices=[('Female', 'Female'), ('Male', 'Male')],
                attrs={'class': 'form-input'}
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-input'})

# Admin and Staff Login Authentication
class StaffAuthenticationForm(AuthenticationForm):

    def confirm_login_allowed(self, user):
        super().confirm_login_allowed(user)

        if not user.is_staff:
            raise ValidationError(
                "Access denied. Only admin/staff accounts can log in.",
                code='not_staff'
            )
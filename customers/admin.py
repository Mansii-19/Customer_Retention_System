from django.contrib import admin
from .models import Customer


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):

    list_display = (
        'customerID',
        'gender',
        'tenure',
        'Contract',
        'MonthlyCharges',
        'TotalCharges',
        'Churn',
    )

    search_fields = ('customerID',)

    list_filter = ('gender', 'Contract', 'Churn')
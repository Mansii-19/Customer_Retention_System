
import csv

from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from django.db.models import Q, Count, Avg
from django.http import HttpResponse
from django.contrib.admin.views.decorators import staff_member_required

from .models import Customer
from .forms import CustomerForm


# Dashboard
@staff_member_required(login_url='login')
def home(request):
    total_customers = Customer.objects.count()
    churned_customers = Customer.objects.filter(Churn='Yes').count()
    retained_customers = Customer.objects.filter(Churn='No').count()
    recent_customers = Customer.objects.order_by('-id')[:5]

    context = {
        'total_customers': total_customers,
        'churned_customers': churned_customers,
        'retained_customers': retained_customers,
        'recent_customers': recent_customers,
    }

    return render(request, 'customers/home.html', context)


# Customer List, Search and Pagination
@staff_member_required(login_url='login')
def customer_list(request):
    search_query = request.GET.get('search', '')

    customers = Customer.objects.all().order_by('customerID')

    if search_query:
        customers = customers.filter(
            Q(customerID__icontains=search_query) |
            Q(gender__icontains=search_query) |
            Q(Contract__icontains=search_query) |
            Q(PaymentMethod__icontains=search_query)
        )

    paginator = Paginator(customers, 10)
    page_obj = paginator.get_page(request.GET.get('page'))

    context = {
        'page_obj': page_obj,
        'search_query': search_query,
    }

    return render(request, 'customers/customer_list.html', context)


# Add Customer
@staff_member_required(login_url='login')
def add_customer(request):
    if request.method == 'POST':
        form = CustomerForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('customer_list')
    else:
        form = CustomerForm()

    return render(request, 'customers/customer_form.html', {'form': form})


# Edit Customer
@staff_member_required(login_url='login')
def edit_customer(request, customer_id):
    customer = get_object_or_404(Customer, id=customer_id)

    if request.method == 'POST':
        form = CustomerForm(request.POST, instance=customer)

        if form.is_valid():
            form.save()
            return redirect('customer_list')
    else:
        form = CustomerForm(instance=customer)

    return render(
        request,
        'customers/edit_customer.html',
        {'form': form, 'customer': customer}
    )


# Delete Customer
@staff_member_required(login_url='login')
def delete_customer(request, customer_id):
    customer = get_object_or_404(Customer, id=customer_id)

    if request.method == 'POST':
        customer.delete()
        return redirect('customer_list')

    return render(
        request,
        'customers/delete_customer.html',
        {'customer': customer}
    )


# Customer Insights
@staff_member_required(login_url='login')
def customer_insights(request):
    total_customers = Customer.objects.count()

    gender_stats = Customer.objects.values('gender').annotate(
        total=Count('id')
    ).order_by('gender')

    for item in gender_stats:
        item['percentage'] = round(
            item['total'] / total_customers * 100, 1
        ) if total_customers else 0

    contract_stats = Customer.objects.values('Contract').annotate(
        total=Count('id')
    ).order_by('Contract')

    for item in contract_stats:
        item['percentage'] = round(
            item['total'] / total_customers * 100, 1
        ) if total_customers else 0

    churned_customers = Customer.objects.filter(Churn='Yes').count()
    retained_customers = Customer.objects.filter(Churn='No').count()

    churn_percentage = round(
        churned_customers / total_customers * 100, 1
    ) if total_customers else 0

    average_monthly_charges = Customer.objects.aggregate(
        average=Avg('MonthlyCharges')
    )['average'] or 0

    average_tenure = Customer.objects.aggregate(
        average=Avg('tenure')
    )['average'] or 0

    context = {
        'total_customers': total_customers,
        'gender_stats': gender_stats,
        'contract_stats': contract_stats,
        'churned_customers': churned_customers,
        'retained_customers': retained_customers,
        'churn_percentage': churn_percentage,
        'average_monthly_charges': average_monthly_charges,
        'average_tenure': average_tenure,
    }

    return render(request, 'customers/customer_insights.html', context)


# Reports and Analytics
@staff_member_required(login_url='login')
def reports(request):
    total_customers = Customer.objects.count()
    churned_customers = Customer.objects.filter(Churn='Yes').count()
    retained_customers = Customer.objects.filter(Churn='No').count()

    contract_stats = Customer.objects.values('Contract').annotate(
        total=Count('id')
    ).order_by('Contract')

    context = {
        'total_customers': total_customers,
        'churned_customers': churned_customers,
        'retained_customers': retained_customers,
        'contract_stats': contract_stats,
    }

    return render(request, 'customers/reports.html', context)


# Export Customer Report as CSV
@staff_member_required(login_url='login')
def export_customers_csv(request):
    customers = Customer.objects.all().order_by('customerID')

    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = (
        'attachment; filename="customer_report.csv"'
    )

    writer = csv.writer(response)

    writer.writerow([
        'Customer ID',
        'Gender',
        'Tenure',
        'Contract',
        'Monthly Charges',
        'Total Charges',
        'Churn Status'
    ])

    for customer in customers:
        writer.writerow([
            customer.customerID,
            customer.gender,
            customer.tenure,
            customer.Contract,
            customer.MonthlyCharges,
            customer.TotalCharges,
            customer.Churn
        ])

    return response

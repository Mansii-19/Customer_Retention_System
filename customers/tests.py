
from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse

from customers.models import Customer


def create_test_customer(customer_id, churn):
    return Customer.objects.create(
        customerID=customer_id,
        gender='Male',
        SeniorCitizen=0,
        Partner='Yes',
        Dependents='No',
        tenure=12,
        PhoneService='Yes',
        MultipleLines='No',
        InternetService='DSL',
        OnlineSecurity='Yes',
        OnlineBackup='No',
        DeviceProtection='No',
        TechSupport='Yes',
        StreamingTV='No',
        StreamingMovies='No',
        Contract='One year',
        PaperlessBilling='Yes',
        PaymentMethod='Electronic check',
        MonthlyCharges=65.50,
        TotalCharges=786.00,
        Churn=churn
    )


# UNIT TESTING
class CustomerModelUnitTests(TestCase):

    def test_customer_string_representation(self):
        customer = create_test_customer('TEST001', 'No')

        self.assertEqual(str(customer), 'TEST001')


# INTEGRATION TESTING
class CustomerIntegrationTests(TestCase):

    def setUp(self):
        self.admin = User.objects.create_user(
            username='testadmin',
            password='TestPassword123',
            is_staff=True
        )

        self.client.force_login(self.admin)

        create_test_customer('TEST001', 'No')
        create_test_customer('TEST002', 'Yes')

    def test_dashboard_displays_customer_statistics(self):
        response = self.client.get(reverse('home'))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context['total_customers'], 2)
        self.assertEqual(response.context['retained_customers'], 1)
        self.assertEqual(response.context['churned_customers'], 1)

    def test_customer_management_displays_records(self):
        response = self.client.get(reverse('customer_list'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'TEST001')
        self.assertContains(response, 'TEST002')

    def test_login_protection_redirects_unauthorized_user(self):
        self.client.logout()

        response = self.client.get(reverse('customer_list'))

        self.assertEqual(response.status_code, 302)

    def test_delete_customer(self):
        customer = Customer.objects.get(customerID='TEST001')

        response = self.client.post(
            reverse('delete_customer', args=[customer.id])
        )

        self.assertFalse(
            Customer.objects.filter(customerID='TEST001').exists()
        )

        self.assertEqual(response.status_code, 302)


    def test_add_customer(self):
        customer_data = {
            'customerID': 'TEST003',
            'gender': 'Female',
            'SeniorCitizen': 0,
            'Partner': 'No',
            'Dependents': 'No',
            'tenure': 6,
            'PhoneService': 'Yes',
            'MultipleLines': 'No',
            'InternetService': 'DSL',
            'OnlineSecurity': 'No',
            'OnlineBackup': 'Yes',
            'DeviceProtection': 'No',
            'TechSupport': 'No',
            'StreamingTV': 'No',
            'StreamingMovies': 'No',
            'Contract': 'Month-to-month',
            'PaperlessBilling': 'Yes',
            'PaymentMethod': 'Electronic check',
            'MonthlyCharges': '55.50',
            'TotalCharges': '333.00',
            'Churn': 'No',
        }

        response = self.client.post(
            reverse('add_customer'),
            data=customer_data
        )

        self.assertEqual(response.status_code, 302)

        self.assertTrue(
            Customer.objects.filter(customerID='TEST003').exists()
        )


    def test_edit_customer(self):
        customer = Customer.objects.get(customerID='TEST001')

        updated_data = {
            'customerID': 'TEST001',
            'gender': 'Female',
            'SeniorCitizen': 0,
            'Partner': 'No',
            'Dependents': 'No',
            'tenure': 24,
            'PhoneService': 'Yes',
            'MultipleLines': 'No',
            'InternetService': 'Fiber optic',
            'OnlineSecurity': 'Yes',
            'OnlineBackup': 'Yes',
            'DeviceProtection': 'No',
            'TechSupport': 'Yes',
            'StreamingTV': 'No',
            'StreamingMovies': 'No',
            'Contract': 'One year',
            'PaperlessBilling': 'Yes',
            'PaymentMethod': 'Mailed check',
            'MonthlyCharges': '75.50',
            'TotalCharges': '1812.00',
            'Churn': 'No',
        }

        response = self.client.post(
            reverse('edit_customer', args=[customer.id]),
            data=updated_data
        )

        customer.refresh_from_db()

        self.assertEqual(response.status_code, 302)
        self.assertEqual(customer.gender, 'Female')
        self.assertEqual(customer.tenure, 24)
        self.assertEqual(customer.MonthlyCharges, 75.50)


    
    def test_search_customer(self):
        response = self.client.get(
            reverse('customer_list'),
            {'search': 'TEST001'}
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'TEST001')
        self.assertNotContains(response, 'TEST002')


    def test_csv_export(self):
        response = self.client.get(
            reverse('export_customers_csv')
        )

        self.assertEqual(response.status_code, 200)

        self.assertEqual(
            response['Content-Type'],
            'text/csv'
        )

        self.assertIn(
            'attachment',
            response['Content-Disposition']
        )

        self.assertContains(response, 'TEST001')
        self.assertContains(response, 'TEST002')

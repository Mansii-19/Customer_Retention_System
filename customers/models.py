from django.db import models


class Customer(models.Model):

    customerID = models.CharField(max_length=20, unique=True)
    gender = models.CharField(max_length=10)
    SeniorCitizen = models.IntegerField()
    Partner = models.CharField(max_length=5)
    Dependents = models.CharField(max_length=5)
    tenure = models.IntegerField()
    PhoneService = models.CharField(max_length=5)
    MultipleLines = models.CharField(max_length=30)
    InternetService = models.CharField(max_length=20)
    OnlineSecurity = models.CharField(max_length=30)
    OnlineBackup = models.CharField(max_length=30)
    DeviceProtection = models.CharField(max_length=30)
    TechSupport = models.CharField(max_length=30)
    StreamingTV = models.CharField(max_length=30)
    StreamingMovies = models.CharField(max_length=30)   
    Contract = models.CharField(max_length=30)
    PaperlessBilling = models.CharField(max_length=5)
    PaymentMethod = models.CharField(max_length=40)
    MonthlyCharges = models.DecimalField(max_digits=10, decimal_places=2)
    TotalCharges = models.DecimalField(max_digits=10, decimal_places=2)
    Churn = models.CharField(max_length=5)

    def __str__(self):
        return self.customerID
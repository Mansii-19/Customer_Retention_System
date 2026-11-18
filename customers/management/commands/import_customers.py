
import csv
from decimal import Decimal
from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand

from customers.models import Customer


class Command(BaseCommand):

    help = "Import customer records from cleaned CSV file"

    def handle(self, *args, **kwargs):

        file_path = (
            Path(settings.BASE_DIR)
            / "data"
            / "processed"
            / "cleaned_customer_data.csv"
        )

        if not file_path.exists():
            self.stdout.write(
                self.style.ERROR("CSV file not found!")
            )
            return

        customers = []

        with open(file_path, "r", encoding="utf-8-sig", newline="") as file:

            reader = csv.DictReader(file)

            for row in reader:

                customer = Customer(
                    customerID=row["customerID"],
                    gender=row["gender"],
                    SeniorCitizen=int(row["SeniorCitizen"]),
                    Partner=row["Partner"],
                    Dependents=row["Dependents"],
                    tenure=int(row["tenure"]),
                    PhoneService=row["PhoneService"],
                    MultipleLines=row["MultipleLines"],
                    InternetService=row["InternetService"],
                    OnlineSecurity=row["OnlineSecurity"],
                    OnlineBackup=row["OnlineBackup"],
                    DeviceProtection=row["DeviceProtection"],
                    TechSupport=row["TechSupport"],
                    StreamingTV=row["StreamingTV"],
                    StreamingMovies=row["StreamingMovies"],
                    Contract=row["Contract"],
                    PaperlessBilling=row["PaperlessBilling"],
                    PaymentMethod=row["PaymentMethod"],
                    MonthlyCharges=Decimal(row["MonthlyCharges"]),
                    TotalCharges=Decimal(row["TotalCharges"]),
                    Churn=row["Churn"],
                )

                customers.append(customer)

        Customer.objects.bulk_create(
            customers,
            batch_size=500,
            ignore_conflicts=True
        )

        total = Customer.objects.count()

        self.stdout.write(
            self.style.SUCCESS(
                f"Import completed! Total customers in database: {total}"
            )
        )

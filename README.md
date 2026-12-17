Customer Retention System

Project Overview

Customer Retention System is a web-based application developed using Python and Django to manage customer information and support customer retention activities. It uses MySQL as its database for storing customer records.

Technologies Used

- Python
- Django
- MySQL
- HTML
- CSS
- JavaScript

Features

- Customer management
- Customer information storage
- Database integration using MySQL
- Web-based application interface

Project Structure

Customer_Retention_System/
│
├── config/             # Django project configuration
├── customers/          # Customer application
├── manage.py           # Django management utility
├── requirements.txt    # Project dependencies
├── .env.example        # Sample environment variables
├── .gitignore          # Files excluded from Git
└── README.md           # Project documentation

Prerequisites

Make sure you have installed:

- Python
- MySQL Server
- Git

Installation and Setup

1. Clone the repository

git clone https://github.com/Mansii-19/Customer_Retention_System.git

2. Navigate to the project directory

cd Customer_Retention_System

3. Create a virtual environment

python -m venv venv

4. Activate the virtual environment

For Windows:

venv\Scripts\activate

5. Install dependencies

pip install -r requirements.txt

6. Configure environment variables

Create a ".env" file by copying ".env.example".

For Windows:

copy .env.example .env

Update the environment variables in ".env" according to your local configuration.

Note: Never upload your actual ".env" file or secret credentials to GitHub.

7. Configure the MySQL database

Make sure MySQL Server is running.

Create a database named "django_db":

CREATE DATABASE django_db;

Update the database credentials in your ".env" file.

8. Apply database migrations

python manage.py migrate

9. Start the development server

python manage.py runserver

10. Open the application

Open the following URL in your browser:

http://127.0.0.1:8000/

Database

The project uses MySQL for storing customer information. Database credentials are configured through environment variables.

Project Status - completed



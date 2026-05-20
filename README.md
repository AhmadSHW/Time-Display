# Time Display - Django Project

A simple Django web application that displays the current date and time.

## Features
- Displays the current date and time on the home page
- Built with Django 6.0.4 and Python 3.13

## Project Structure
time_display_project/
├── mysite/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── time_display/
│   ├── templates/
│   │   └── index.html
│   └── views.py
└── manage.py

## How It Works
- views.py uses Python's datetime module to get the current time
- The time is passed to the template via a context dictionary
- index.html displays the time using Django's {{ time }} template tag

## Technologies Used
- Python 3.13
- Django 6.0.4

Developed by Ahmad Alshwiki
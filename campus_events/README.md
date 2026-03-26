# 1. Django Project Setup
## Create Project :
    django-admin startproject campus_events
## Change to Project Directory
    cd campus_events
## Create App inside project directory
    python manage.py startapp events_app
## Register created app in project/settings.py in this case campus_events/setting.py (INSTALLED_APPS)
    'events_app.apps.EventsAppConfig' #
        # <appname>.apps.config # config is classname in <appname>/apps.py

# 2. Models and Database Integration
## Add class Category and class Event respectively in events_app/models.py for migration
## Run Migration
    python manage.py makemigrations events_app
    python manage.py migrate
    python manage.py sqlmigrate events_app 0001

## To remove model and migrate again
    python manage.py showmigrations events_app
    python manage.py migrate events_app zero
    python manage.py makemigrations events_app
    python manage.py migrate


# 3. Admin Interface in events_app/admin.py register models Category, Event
## Create Superuser
    python manage.py createsuperuser
## check login using link
    http://127.0.0.1:8000/admin

# 4. View and URL Mapping
## Views implementation in events_app/views.py
## import models
    from .models import Event, Category
## define function to create event and add logic to get data from database and redirect to template(Views)
## connect url in campus_events/urls.py

# 5. Templates and Frontend
## create templates folder in events_app folder and add file for each page i.e. base.html : base template for all template which includes navigation, index.html : includes welcome, event_list : list of approved events, event_detail : detail of approved event, event_create : area for user to create new event that needs approval of admin to show in list, category_list : list of category provided by admin, category_events : list of approved events within that category which is approved by admin

# 6. Security Measures
## {% csrf_token %} added in form of event_create
## Safe Object Retrieval using get_object_or_404() and create events_app/templates/404.html and events_app/templates/500.html and set DEBUG = false in settings.py

# Run project
    python manage.py runserver
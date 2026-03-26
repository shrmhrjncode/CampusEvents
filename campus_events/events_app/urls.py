from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('event_list', views.event_list, name='event_list'),
    path('event_detail/<int:event_id>', views.event_detail, name='event_detail'),
    path('event_create', views.event_create, name='event_create'),
    path('category_list', views.category_list, name='category_list'),
    path('category_event/<int:category_id>', views.category_event,name='category_event'),
]
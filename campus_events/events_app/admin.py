from django.contrib import admin
from .models import Category, Event

admin.site.register(Category) # or @admin.register(Category)
class Category(admin.ModelAdmin):

    list_display = ('name',)
    search_fields = ('name',)


admin.site.register(Event) # or @admin.register(Event)
class Event(admin.ModelAdmin):

    list_display = (
        'title',
        'category',
        'start_datetime',
        'is_approved'
    )

    list_filter = (
        'is_approved',
        'category'
    )

    search_fields = (
        'title',
        'location',
        'contact_name'
    )
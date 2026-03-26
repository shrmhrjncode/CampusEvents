from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Event, Category
from datetime import datetime

def home(request):
    return render(request, 'index.html')

def event_list(request): # list of admin approved events
    eventQuerySet = Event.objects.filter(is_approved=True) # Event.objects.all()
    return render(request, 'event_list.html', {'event' : eventQuerySet})

def event_detail(request, event_id): # detail of admin approved event

    event = get_object_or_404(
        Event,
        id=event_id,
        is_approved=True
    )

    return render(request, 'event_detail.html', {'event': event})

def category_list(request): # list of all category
    categoryQuerySet = Category.objects.all()
    return render(request, 'category_list.html', {'category' : categoryQuerySet})

def category_event(request, category_id): # list of all approved events within the category

    category = get_object_or_404(Category,id=category_id)
    events = Event.objects.filter(
        category=category,
        is_approved=True
    )

    return render(request,'category_events.html',{
        'category': category,
        'events': events
    })

def event_create(request): # create new event
    categoryQuerySet = Category.objects.all() # get list of all category for drop down

    if request.method == 'POST': # form submission
        title = title = request.POST.get('title')
        description = request.POST.get('description')
        location = request.POST.get('location')
        start_datetime = request.POST.get('start_datetime')
        end_datetime = request.POST.get('end_datetime')
        category_id = request.POST.get('category')
        contact_name = request.POST.get('contact_name')
        contact_email = request.POST.get('contact_email')

        # -------- VALIDATION --------

        # Check required fields
        if not title or not location or not start_datetime or not end_datetime:
            messages.error(request, "Please fill all required fields: Title, Location, Start Date Time, End Date Time.")
            return render(request, 'event_create.html', {'category' : categoryQuerySet})

        # Check email format (basic check)
        if "@" not in contact_email or '.' not in contact_email:
            messages.error(request, "Enter a valid email address.")
            return render(request, 'event_create.html', {'category': categoryQuerySet})

        # Convert datetime for comparison
        start = datetime.fromisoformat(start_datetime)
        end = datetime.fromisoformat(end_datetime)

        # Check datetime logic
        if end <= start:
            messages.error(request, "End datetime must be after start datetime.")
            return render(request, 'event_create.html', {'category': categoryQuerySet})


        category = Category.objects.get(id=category_id) # get selected category from id

        # Create new event where is_approved will be False by default
        Event.objects.create(
            title=title,
            description=description,
            location=location,
            start_datetime=start_datetime,
            end_datetime=end_datetime,
            category=category,
            contact_name=contact_name,
            contact_email=contact_email
        )

        # Confirmation message
        messages.success(
            request,
            "Event added successfully. Event approval pending by admin."
        )

        # Redirect to event list
        return redirect('event_list')

    # show form for get request
    return render(request, 'event_create.html', {'category' : categoryQuerySet})
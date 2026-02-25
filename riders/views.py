from datetime import date as dt_date
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required

from .models import Event, EventApplication
from .forms import EventApplicationForm


# ✅ Home page
def home(request):
    return render(request, "riders/intro.html")


# ✅ Upcoming Events page
@login_required(login_url='login')
def upcoming_events(request):
    events = Event.objects.filter(date__gte=dt_date.today()).order_by("date", "time")
    return render(request, "riders/upcoming.html", {"events": events})


# ✅ All Events page
@login_required(login_url='login')
def all_events(request):
    q = request.GET.get("q", "").strip()
    events = Event.objects.all()

    if q:
        # simple search
        events = events.filter(title__icontains=q) | events.filter(location__icontains=q)

    return render(request, "riders/events.html", {"events": events, "q": q})


# ✅ Event Detail page (with apply option)
@login_required(login_url='login')
def event_detail(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    has_applied = EventApplication.objects.filter(user=request.user, event=event).exists() if request.user.is_authenticated else False
    
    if request.method == "POST" and request.user.is_authenticated:
        form = EventApplicationForm(request.POST)
        if form.is_valid():
            application = form.save(commit=False)
            application.user = request.user
            application.event = event
            application.save()
            messages.success(request, f"Successfully applied to {event.title}!")
            return redirect("event_detail", event_id=event.id)
    else:
        form = EventApplicationForm()
    
    return render(request, "riders/event_detail.html", {
        "event": event,
        "form": form,
        "has_applied": has_applied
    })


# ✅ Apply to Event
@login_required(login_url='login')
def apply_event(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    
    # Check if already applied
    if EventApplication.objects.filter(user=request.user, event=event).exists():
        messages.warning(request, "You have already applied to this event.")
        return redirect("event_detail", event_id=event.id)
    
    if request.method == "POST":
        form = EventApplicationForm(request.POST)
        if form.is_valid():
            application = form.save(commit=False)
            application.user = request.user
            application.event = event
            application.save()
            messages.success(request, f"Successfully applied to {event.title}!")
            return redirect("profile")
    else:
        form = EventApplicationForm()
    
    return render(request, "riders/apply_event.html", {"event": event, "form": form})


# ✅ Profile page (user)
@login_required(login_url='login')
def profile(request):
    # Get upcoming events user has applied to
    applied_events = EventApplication.objects.filter(
        user=request.user,
        event__date__gte=dt_date.today()
    ).select_related('event').order_by('event__date', 'event__time')
    
    return render(request, "riders/profile.html", {"applied_events": applied_events})


# ✅ Register
def register_view(request):
    if request.user.is_authenticated:
        return redirect("profile")

    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        email = request.POST.get("email", "").strip()
        password = request.POST.get("password", "")
        password2 = request.POST.get("password2", "")

        if not username or not password:
            messages.error(request, "Username and password required.")
            return redirect("register")

        if password != password2:
            messages.error(request, "Passwords do not match.")
            return redirect("register")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return redirect("register")

        User.objects.create_user(username=username, email=email, password=password)
        messages.success(request, "Account created. Please login.")
        return redirect("login")

    return render(request, "riders/register.html")


# ✅ Login
def login_view(request):
    if request.user.is_authenticated:
        return redirect("profile")

    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("profile")

        messages.error(request, "Invalid username or password.")
        return redirect("login")

    return render(request, "riders/login.html")


# ✅ Logout
def logout_view(request):
    if request.method == "POST":
        logout(request)
        messages.success(request, "You have been logged out successfully!")
        return redirect("home")
    return redirect("home")

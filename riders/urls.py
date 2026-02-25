from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),

    path("upcoming/", views.upcoming_events, name="upcoming"),
    path("events/", views.all_events, name="events"),
    path("event/<int:event_id>/", views.event_detail, name="event_detail"),
    path("event/<int:event_id>/apply/", views.apply_event, name="apply_event"),

    path("profile/", views.profile, name="profile"),

    # Auth
    path("register/", views.register_view, name="register"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
]
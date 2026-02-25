from django.contrib import admin
from .models import Event, EventApplication

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ("title", "location", "date", "time")
    search_fields = ("title", "location")
    list_filter = ("date",)


@admin.register(EventApplication)
class EventApplicationAdmin(admin.ModelAdmin):
    list_display = ("name", "event", "bike_type", "email", "applied_at")
    search_fields = ("name", "email", "event__title")
    list_filter = ("bike_type", "applied_at", "event")
    readonly_fields = ("applied_at",)

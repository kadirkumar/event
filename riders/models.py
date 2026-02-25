from django.db import models
from django.contrib.auth.models import User

class Event(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    location = models.CharField(max_length=200)
    date = models.DateField()
    time = models.TimeField()
    image = models.ImageField(upload_to="events/", blank=True, null=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["date", "time"]

    def __str__(self):
        return f"{self.title} ({self.location})"


class EventApplication(models.Model):
    BIKE_TYPES = [
        ('Road', 'Road'),
        ('Mountain', 'Mountain'),
        ('Hybrid', 'Hybrid'),
        ('Cruiser', 'Cruiser'),
        ('BMX', 'BMX'),
        ('Electric', 'Electric'),
        ('Other', 'Other'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='applications')
    name = models.CharField(max_length=200)
    bike_type = models.CharField(max_length=50, choices=BIKE_TYPES)
    email = models.EmailField()
    applied_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'event')
        ordering = ['-applied_at']

    def __str__(self):
        return f"{self.name} - {self.event.title}"
from django import forms
from .models import EventApplication


class EventApplicationForm(forms.ModelForm):
    class Meta:
        model = EventApplication
        fields = ['name', 'bike_type', 'email']
        labels = {
            'name': 'Full Name',
            'bike_type': 'Bike Type',
            'email': 'Email Address',
        }
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Enter your full name'}),
            'bike_type': forms.Select(),
            'email': forms.EmailInput(attrs={'placeholder': 'Enter your email'}),
        }

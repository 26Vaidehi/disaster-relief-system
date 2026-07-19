from django import forms
from .models import HelpRequest


class HelpRequestForm(forms.ModelForm):
    class Meta:
        model = HelpRequest
        fields = ['disaster_type', 'description', 'latitude', 'longitude','image']
        widgets = {
            'latitude': forms.HiddenInput(),
            'longitude': forms.HiddenInput(),
            'description': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Describe your situation...'}),
        }
        
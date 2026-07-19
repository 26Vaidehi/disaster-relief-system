from django import forms
from .models import Shelter, Supply


class ShelterForm(forms.ModelForm):
    class Meta:
        model = Shelter
        fields = ['name', 'address', 'latitude', 'longitude', 'capacity']
        widgets = {
            'latitude': forms.HiddenInput(),
            'longitude': forms.HiddenInput(),
        }


class SupplyForm(forms.ModelForm):
    class Meta:
        model = Supply
        fields = ['supply_type', 'item_name', 'quantity', 'shelter']
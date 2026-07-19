from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import ShelterForm, SupplyForm
from .models import Shelter, Supply


@login_required
def add_shelter_view(request):
    if request.method == 'POST':
        form = ShelterForm(request.POST)
        if form.is_valid():
            shelter = form.save(commit=False)
            shelter.ngo = request.user
            shelter.save()
            messages.success(request, 'Shelter added successfully!')
            return redirect('home')
    else:
        form = ShelterForm()
    return render(request, 'resources/add_shelter.html', {'form': form})


@login_required
def add_supply_view(request):
    if request.method == 'POST':
        form = SupplyForm(request.POST)
        if form.is_valid():
            supply = form.save(commit=False)
            supply.ngo = request.user
            supply.save()
            messages.success(request, 'Supply added successfully!')
            return redirect('home')
    else:
        form = SupplyForm()
        form.fields['shelter'].queryset = Shelter.objects.filter(ngo=request.user)
    return render(request, 'resources/add_supply.html', {'form': form})
import json
from .models import Shelter


@login_required
def find_shelter_view(request):
    shelters = Shelter.objects.filter(is_active=True)
    shelters_data = [
        {
            'name': s.name,
            'address': s.address,
            'latitude': s.latitude,
            'longitude': s.longitude,
            'capacity': s.capacity,
        }
        for s in shelters
    ]
    return render(request, 'resources/find_shelter.html', {
        'shelters_json': json.dumps(shelters_data)
    })
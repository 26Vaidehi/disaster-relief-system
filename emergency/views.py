from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import HelpRequestForm
from .utils import get_weather


@login_required
def request_help_view(request):
    if request.method == 'POST':
        form = HelpRequestForm(request.POST, request.FILES)
        if form.is_valid():
            help_request = form.save(commit=False)
            help_request.victim = request.user
            help_request.save()
            messages.success(request, 'Help request submitted! Volunteers have been notified.')
            return redirect('home')
    else:
        form = HelpRequestForm()

    return render(request, 'emergency/request_help.html', {'form': form})

from django.shortcuts import get_object_or_404
from .models import HelpRequest


@login_required
def available_requests_view(request):
    requests_list = HelpRequest.objects.filter(status='PENDING').order_by('-created_at')
    for r in requests_list:
        r.weather = get_weather(r.latitude, r.longitude)
    return render(request, 'emergency/available_requests.html', {'requests': requests_list})


@login_required
def accept_request_view(request, request_id):
    help_request = get_object_or_404(HelpRequest, id=request_id)
    help_request.volunteer = request.user
    help_request.status = 'ACCEPTED'
    help_request.save()
    messages.success(request, 'Request accepted! Please proceed to help.')
    return redirect('my_rescues')


@login_required
def my_rescues_view(request):
    requests_list = HelpRequest.objects.filter(volunteer=request.user).order_by('-created_at')
    for r in requests_list:
        r.weather = get_weather(r.latitude, r.longitude)
    return render(request, 'emergency/my_rescues.html', {'requests': requests_list})


@login_required
def update_status_view(request, request_id):
    help_request = get_object_or_404(HelpRequest, id=request_id, volunteer=request.user)
    if request.method == 'POST':
        help_request.status = 'RESOLVED'
        help_request.save()
        messages.success(request, 'Marked as resolved!')
    return redirect('my_rescues')

from django.http import JsonResponse


@login_required
def update_location_view(request, request_id):
    if request.method == 'POST':
        help_request = get_object_or_404(HelpRequest, id=request_id, volunteer=request.user)
        help_request.volunteer_latitude = request.POST.get('latitude')
        help_request.volunteer_longitude = request.POST.get('longitude')
        help_request.save()
        return JsonResponse({'status': 'ok'})
    return JsonResponse({'status': 'error'}, status=400)


@login_required
def get_location_view(request, request_id):
    help_request = get_object_or_404(HelpRequest, id=request_id, victim=request.user)
    return JsonResponse({
        'latitude': help_request.volunteer_latitude,
        'longitude': help_request.volunteer_longitude,
        'status': help_request.status,
    })


@login_required
def my_requests_view(request):
    requests = HelpRequest.objects.filter(victim=request.user).order_by('-created_at')
    return render(request, 'emergency/my_requests.html', {'requests': requests})


@login_required
def track_volunteer_view(request, request_id):
    help_request = get_object_or_404(HelpRequest, id=request_id, victim=request.user)
    return render(request, 'emergency/track_volunteer.html', {'help_request': help_request})
from django.shortcuts import render
from django.shortcuts import get_object_or_404
# Create your views here.
from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import RegisterForm


def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, 'Account created successfully! Please login.')
            return redirect('login')
    else:
        form = RegisterForm()

    return render(request, 'accounts/register.html', {'form': form})

from django.contrib.auth.decorators import login_required

@login_required
def home_view(request):
    return render(request, 'accounts/home.html', {'user': request.user})

from django.contrib.auth.decorators import user_passes_test
from .models import User
from emergency.models import HelpRequest


def is_admin(user):
    return user.role == 'ADMIN'


@login_required
@user_passes_test(is_admin)
def admin_dashboard_view(request):
    pending_volunteers = User.objects.filter(role='VOLUNTEER', is_verified=False)
    pending_ngos = User.objects.filter(role='NGO', is_verified=False)
    all_requests = HelpRequest.objects.all().order_by('-created_at')
    context = {
        'pending_volunteers': pending_volunteers,
        'pending_ngos': pending_ngos,
        'all_requests': all_requests,
    }
    return render(request, 'accounts/admin_dashboard.html', context)


@login_required
@user_passes_test(is_admin)
def verify_user_view(request, user_id):
    user_to_verify = get_object_or_404(User, id=user_id)
    user_to_verify.is_verified = True
    user_to_verify.save()
    messages.success(request, f'{user_to_verify.username} verified successfully!')
    return redirect('admin_dashboard')
from django.contrib import admin
from .models import HelpRequest


@admin.register(HelpRequest)
class HelpRequestAdmin(admin.ModelAdmin):
    list_display = ['victim', 'disaster_type', 'status', 'volunteer', 'created_at']
    list_filter = ['status', 'disaster_type']
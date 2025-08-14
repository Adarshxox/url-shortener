from django.contrib import admin
from .models import Link

@admin.register(Link)
class LinkAdmin(admin.ModelAdmin):
    list_display = ("code", "original_url", "click_count", "created_at", "expires_at", "last_accessed")
    search_fields = ("code", "original_url", "note")
    list_filter = ("created_at", "expires_at")
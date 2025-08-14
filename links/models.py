from django.db import models
from django.utils import timezone
from django.core.validators import URLValidator, RegexValidator

class Link(models.Model):
    original_url = models.URLField(max_length=2048, validators=[URLValidator()])
    code = models.SlugField(
        max_length=32, unique=True,
        validators=[RegexValidator(r"^[A-Za-z0-9_-]+$")]
    )
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField(null=True, blank=True)
    click_count = models.PositiveIntegerField(default=0)
    last_accessed = models.DateTimeField(null=True, blank=True)
    note = models.CharField(max_length=120, blank=True, help_text="Optional label")

    class Meta:
        indexes = [models.Index(fields=["code"])]
        ordering = ["-created_at"]

    def is_active(self):
        return not self.expires_at or timezone.now() < self.expires_at

    def __str__(self):
        return f"{self.code} -> {self.original_url}"
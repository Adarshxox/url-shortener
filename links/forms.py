from django import forms
from django.core.validators import RegexValidator
from django.utils import timezone

slug_validator = RegexValidator(r"^[A-Za-z0-9_-]+$", "Only letters, numbers, _ and - are allowed.")

class ShortenForm(forms.Form):
    original_url = forms.URLField(
        label="Long URL",
        widget=forms.URLInput(attrs={"placeholder": "https://example.com/some/very/long/path"}),
    )
    custom_code = forms.CharField(
        label="Custom slug (optional)",
        required=False,
        validators=[slug_validator],
        widget=forms.TextInput(attrs={"placeholder": "your-alias"}),
        max_length=32,
    )
    expires_in_days = forms.IntegerField(
        label="Expiry (days, optional)",
        required=False,
        min_value=1, max_value=365,
        widget=forms.NumberInput(attrs={"placeholder": "e.g. 30"})
    )
    note = forms.CharField(label="Note (optional)", required=False, max_length=120)

    def clean_original_url(self):
        url = self.cleaned_data["original_url"].strip()
        # enforce scheme
        if not (url.startswith("http://") or url.startswith("https://")):
            url = "https://" + url
        return url

    def expiry_dt(self):
        days = self.cleaned_data.get("expires_in_days")
        return timezone.now() + timezone.timedelta(days=days) if days else None

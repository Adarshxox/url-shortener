from django.test import TestCase
from django.urls import reverse
from django.utils import timezone
from .models import Link

class ShortenerTests(TestCase):
    def test_create_and_follow(self):
        l = Link.objects.create(original_url="https://example.com", code="abc123")
        r = self.client.get("/abc123")
        self.assertEqual(r.status_code, 302)
        self.assertEqual(r["Location"], "https://example.com")

    def test_expired(self):
        l = Link.objects.create(original_url="https://example.com", code="dead",
                                expires_at=timezone.now() - timezone.timedelta(days=1))
        r = self.client.get("/dead")
        self.assertEqual(r.status_code, 404)

    def test_form_flow(self):
        r = self.client.post(reverse("create_link"), {
            "original_url": "example.com/hello",
            "custom_code": "", "expires_in_days": "", "note": "demo"
        })
        self.assertEqual(r.status_code, 302)  # redirect to analytics

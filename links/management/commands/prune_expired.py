from django.core.management.base import BaseCommand
from django.utils import timezone
from links.models import Link

class Command(BaseCommand):
    help = "Delete expired links"

    def handle(self, *args, **kwargs):
        qs = Link.objects.exclude(expires_at=None).filter(expires_at__lt=timezone.now())
        n = qs.count()
        qs.delete()
        self.stdout.write(self.style.SUCCESS(f"Deleted {n} expired links"))

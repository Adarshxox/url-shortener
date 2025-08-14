from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import F
from django.http import HttpResponseRedirect, HttpResponse, Http404
from django.urls import reverse
from django.utils import timezone
from django.views.decorators.http import require_http_methods
import io
import qrcode

from .models import Link
from .forms import ShortenForm
from .utils import generate_code

def home(request):
    form = ShortenForm()
    latest = Link.objects.all()[:8]  # show recent links (admin global view)
    return render(request, "links/home.html", {"form": form, "latest": latest})

@require_http_methods(["POST"])
def create_link(request):
    form = ShortenForm(request.POST)
    if not form.is_valid():
        return render(request, "links/home.html", {"form": form, "latest": Link.objects.all()[:8]})

    code = form.cleaned_data.get("custom_code") or generate_code()
    # ensure uniqueness; if collision, regenerate a few times
    attempts = 0
    while Link.objects.filter(code=code).exists():
        if form.cleaned_data.get("custom_code"):
            form.add_error("custom_code", "That slug is taken. Try another.")
            return render(request, "links/home.html", {"form": form, "latest": Link.objects.all()[:8]})
        code = generate_code()
        attempts += 1
        if attempts > 5:
            form.add_error(None, "Could not generate a unique code. Please try again.")
            return render(request, "links/home.html", {"form": form, "latest": Link.objects.all()[:8]})

    link = Link.objects.create(
        original_url=form.cleaned_data["original_url"],
        code=code,
        expires_at=form.expiry_dt(),
        note=form.cleaned_data.get("note", "").strip(),
    )
    return redirect("analytics", code=link.code)

def follow(request, code):
    link = get_object_or_404(Link, code=code)
    if not link.is_active():
        raise Http404("This short link has expired.")
    Link.objects.filter(pk=link.pk).update(
        click_count=F("click_count") + 1, last_accessed=timezone.now()
    )
    return HttpResponseRedirect(link.original_url)

def analytics(request, code):
    link = get_object_or_404(Link, code=code)
    base = request.build_absolute_uri("/")
    short_url = base + link.code
    return render(request, "links/analytics.html", {"link": link, "short_url": short_url})

def qr_png(request, code):
    link = get_object_or_404(Link, code=code)
    base = request.build_absolute_uri("/")
    short_url = base + link.code
    img = qrcode.make(short_url)
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return HttpResponse(buf.getvalue(), content_type="image/png")

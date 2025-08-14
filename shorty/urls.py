"""
URL configuration for shorty project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, re_path
from links import views as v

urlpatterns = [
    path('admin/', admin.site.urls),
    path("", v.home, name="home"),
    path("create/", v.create_link, name="create_link"),
    path("a/<slug:code>/", v.analytics, name="analytics"),
    path("q/<slug:code>.png", v.qr_png, name="qr_png"),
    # catch-all for short codes (letters, numbers, dashes, underscores)
    re_path(r"^(?P<code>[A-Za-z0-9_-]{3,32})$", v.follow, name="follow"),
]

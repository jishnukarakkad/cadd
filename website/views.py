from django.shortcuts import render
from .models import Banner, Course

def base(request):
    banners = Banner.objects.filter(is_active=True)
    courses = Course.objects.filter(is_active=True)
    return render(request, 'website/base.html', {'banners': banners, 'courses': courses})

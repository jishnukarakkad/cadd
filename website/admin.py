from django.contrib import admin
from .models import Banner, Course

@admin.register(Banner)
class BannerAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_active')
    list_editable = ('is_active',)

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('title', 'price', 'duration', 'mode', 'is_active')
    list_filter = ('mode', 'is_active')
    list_editable = ('price', 'duration', 'mode', 'is_active')
    search_fields = ('title',)

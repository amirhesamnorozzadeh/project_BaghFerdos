
from django.contrib import admin
from .models import WorkshopStatus, Workshop, WorkshopGallery


@admin.register(WorkshopStatus)
class WorkshopStatusAdmin(admin.ModelAdmin):
    list_display = ('id', 'code', 'title')


@admin.register(Workshop)
class WorkshopAdmin(admin.ModelAdmin):
    list_display = ('title', 'workshop_date', 'status', 'instructor_name')


@admin.register(WorkshopGallery)
class WorkshopGalleryAdmin(admin.ModelAdmin):
    list_display = ('id', 'workshop', 'image_name')

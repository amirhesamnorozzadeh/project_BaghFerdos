from django.contrib import admin
from .models import *


@admin.register(Memory)
class MemoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'memory_date', 'is_active')


@admin.register(MemoryGallery)
class MemoryGalleryAdmin(admin.ModelAdmin):
    list_display = ('id', 'memory', 'image_name')

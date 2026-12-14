from django.contrib import admin

from apps.Places.models import *


@admin.register(Place)
class PlaceAdmin(admin.ModelAdmin):
    list_display = ('title', 'visit_day', 'visit_time')


@admin.register(VisitorType)
class VisitorTypeAdmin(admin.ModelAdmin):
    list_display = ('id', 'code')


@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ('visitor_type', 'place' , 'price')
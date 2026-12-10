
from django.contrib import admin
from .models import Subject, TimetableSlot


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)


@admin.register(TimetableSlot)
class TimetableSlotAdmin(admin.ModelAdmin):
    list_display = ('day', 'time_slot', 'subject')
    list_filter = ('day', 'time_slot', 'subject')
    search_fields = ('subject__name',)
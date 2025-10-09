from django.contrib import admin
from .models import Note

# Register your models here.

@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    list_display = ("note_title", "owner", "last_update")
    readonly_fields = ("note_id", "created_on", "last_update")
import uuid
from django.db import models
from django.utils import timezone
from django.conf import settings

# Create your models here.

class Note(models.Model):
    note_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="notes")
    note_title = models.CharField(max_length=255)
    note_content = models.TextField(blank=True)
    last_update = models.DateTimeField(auto_now=True)
    created_on = models.DateTimeField(default=timezone.now)

    class Meta:
        indexes = [
            models.Index(fields=["owner"]),
            models.Index(fields=["last_update"]),
        ]
        ordering = ["-last_update"]

    def __str__(self):
        return self.note_title
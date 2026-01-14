from django.db import models
from django.conf import settings


class Event(models.Model):
    """Event/Appointment model"""
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='owned_events'
    )
    group = models.ForeignKey(
        'groups.Group',
        on_delete=models.CASCADE,
        related_name='events',
        null=True,
        blank=True,
        help_text='If null, this is a personal event'
    )
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    location = models.CharField(max_length=255, blank=True)
    start_at = models.DateTimeField()
    end_at = models.DateTimeField()
    all_day = models.BooleanField(default=False)
    recurrence_rule = models.CharField(max_length=255, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'events'
        ordering = ['start_at']
        indexes = [
            models.Index(fields=['start_at', 'end_at']),
            models.Index(fields=['group']),
        ]
    
    def __str__(self):
        return f"{self.title} - {self.start_at}"


class EventAttendee(models.Model):
    """Event attendees with status"""
    STATUS_CHOICES = [
        ('accepted', 'Accepted'),
        ('declined', 'Declined'),
        ('tentative', 'Tentative'),
    ]
    
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='attendees')
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='event_attendances'
    )
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='tentative')
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'event_attendees'
        unique_together = ['event', 'user']
    
    def __str__(self):
        return f"{self.user.email} - {self.event.title} ({self.status})"

from django.db import models


class Holiday(models.Model):
    """Holiday model for caching holidays"""
    country = models.CharField(max_length=2, default='BR')  # ISO country code
    region = models.CharField(max_length=100, blank=True)  # State/city
    date = models.DateField()
    name = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'holidays'
        unique_together = ['country', 'region', 'date']
        indexes = [
            models.Index(fields=['country', 'date']),
        ]
    
    def __str__(self):
        return f"{self.name} ({self.date})"

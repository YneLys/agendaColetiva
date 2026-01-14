from datetime import datetime, timedelta
from django.utils import timezone
from django.db.models import Q
from apps.events.models import Event, EventAttendee


def find_available_slots(group_id, user_ids, start_date, end_date, duration_minutes):
    """
    Find available time slots for a group of users within a date range.
    
    Args:
        group_id: ID of the group
        user_ids: List of user IDs to check availability for
        start_date: Start of date range
        end_date: End of date range
        duration_minutes: Duration of the desired slot in minutes
    
    Returns:
        List of available time slots
    """
    # Get all events for the users in the date range
    events = Event.objects.filter(
        Q(group_id=group_id) | Q(group__isnull=True),
        Q(attendees__user_id__in=user_ids, attendees__status='accepted') |
        Q(owner_id__in=user_ids, group__isnull=True),
        start_at__gte=start_date,
        start_at__lte=end_date
    ).distinct().order_by('start_at')
    
    # Convert to timezone-aware if needed
    if timezone.is_naive(start_date):
        start_date = timezone.make_aware(start_date)
    if timezone.is_naive(end_date):
        end_date = timezone.make_aware(end_date)
    
    # Generate all possible slots
    slots = []
    current = start_date
    
    while current + timedelta(minutes=duration_minutes) <= end_date:
        slot_end = current + timedelta(minutes=duration_minutes)
        slots.append({
            'start': current,
            'end': slot_end,
            'available': True
        })
        current += timedelta(minutes=30)  # Check every 30 minutes
    
    # Mark slots as unavailable if they conflict with events
    for event in events:
        event_start = event.start_at
        event_end = event.end_at
        
        for slot in slots:
            # Check if slot overlaps with event
            if not (slot['end'] <= event_start or slot['start'] >= event_end):
                slot['available'] = False
    
    # Return only available slots
    return [slot for slot in slots if slot['available']]

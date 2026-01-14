from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from django.utils.dateparse import parse_datetime
from datetime import timedelta
from .services import find_available_slots


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def find_slots(request):
    """
    Find available time slots for a group of users.
    
    Expected payload:
    {
        "group_id": 1,
        "user_ids": [1, 2, 3],
        "start_date": "2024-01-01T00:00:00Z",
        "end_date": "2024-01-31T23:59:59Z",
        "duration_minutes": 60
    }
    """
    group_id = request.data.get('group_id')
    user_ids = request.data.get('user_ids', [])
    start_date_str = request.data.get('start_date')
    end_date_str = request.data.get('end_date')
    duration_minutes = request.data.get('duration_minutes', 60)
    
    if not all([group_id, start_date_str, end_date_str]):
        return Response(
            {'error': 'group_id, start_date, and end_date are required'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    start_date = parse_datetime(start_date_str)
    end_date = parse_datetime(end_date_str)
    
    if not start_date or not end_date:
        return Response(
            {'error': 'Invalid date format. Use ISO 8601 format.'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    # If no user_ids provided, use all members of the group
    if not user_ids:
        from apps.groups.models import Group
        try:
            group = Group.objects.get(id=group_id)
            user_ids = list(group.members.values_list('user_id', flat=True))
        except Group.DoesNotExist:
            return Response(
                {'error': 'Group not found'},
                status=status.HTTP_404_NOT_FOUND
            )
    
    slots = find_available_slots(
        group_id=group_id,
        user_ids=user_ids,
        start_date=start_date,
        end_date=end_date,
        duration_minutes=duration_minutes
    )
    
    # Format response
    formatted_slots = [
        {
            'start': slot['start'].isoformat(),
            'end': slot['end'].isoformat(),
        }
        for slot in slots
    ]
    
    return Response({
        'slots': formatted_slots,
        'count': len(formatted_slots)
    })

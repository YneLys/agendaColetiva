from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.utils import timezone
from django.db.models import Q
from .models import Event, EventAttendee
from .serializers import EventSerializer, EventCreateSerializer, EventAttendeeSerializer


class EventViewSet(viewsets.ModelViewSet):
    serializer_class = EventSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['title', 'description', 'location']
    ordering_fields = ['start_at', 'created_at']
    ordering = ['start_at']
    
    def get_queryset(self):
        user = self.request.user
        # Get personal events (no group) or events from user's groups
        return Event.objects.filter(
            Q(owner=user, group__isnull=True) |  # Personal events
            Q(group__members__user=user)  # Group events where user is member
        ).distinct()
    
    def get_serializer_class(self):
        if self.action == 'create':
            return EventCreateSerializer
        return EventSerializer
    
    def perform_create(self, serializer):
        event = serializer.save()
        # Broadcast WebSocket event
        self._broadcast_event('event_created', event)
    
    def perform_update(self, serializer):
        event = serializer.save()
        # Broadcast WebSocket event
        self._broadcast_event('event_updated', event)
    
    def perform_destroy(self, instance):
        event_id = instance.id
        group_id = instance.group_id if hasattr(instance, 'group_id') else None
        instance.delete()
        # Broadcast WebSocket event
        if group_id:
            self._broadcast_event('event_deleted', {'id': event_id, 'group_id': group_id})
    
    def _broadcast_event(self, event_type, event_data):
        """Broadcast event via WebSocket"""
        try:
            from channels.layers import get_channel_layer
            from asgiref.sync import async_to_sync
            
            channel_layer = get_channel_layer()
            if channel_layer:
                group_id = event_data.group_id if hasattr(event_data, 'group_id') else event_data.get('group_id')
                if group_id:
                    async_to_sync(channel_layer.group_send)(
                        f'group_{group_id}',
                        {
                            'type': 'event_notification',
                            'event_type': event_type,
                            'data': EventSerializer(event_data).data if hasattr(event_data, 'id') else event_data
                        }
                    )
        except Exception:
            # Silently fail if WebSocket is not available
            pass
    
    @action(detail=True, methods=['post'])
    def add_attendee(self, request, pk=None):
        """Add an attendee to the event"""
        event = self.get_object()
        user_id = request.data.get('user_id')
        status_choice = request.data.get('status', 'tentative')
        
        if not user_id:
            return Response(
                {'error': 'user_id is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        from apps.accounts.models import User
        try:
            user = User.objects.get(id=user_id)
        except User.DoesNotExist:
            return Response(
                {'error': 'User not found'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        # Check if user can see this event
        if event.group and not event.group.members.filter(user=user).exists():
            return Response(
                {'error': 'User is not a member of the group'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        attendee, created = EventAttendee.objects.get_or_create(
            event=event,
            user=user,
            defaults={'status': status_choice}
        )
        
        if not created:
            attendee.status = status_choice
            attendee.save()
        
        serializer = EventAttendeeSerializer(attendee)
        return Response(serializer.data, status=status.HTTP_201_CREATED if created else status.HTTP_200_OK)
    
    @action(detail=False, methods=['get'])
    def personal(self, request):
        """Get only personal events (no group)"""
        events = self.get_queryset().filter(group__isnull=True)
        serializer = self.get_serializer(events, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def group(self, request):
        """Get events from a specific group"""
        group_id = request.query_params.get('group_id')
        if not group_id:
            return Response(
                {'error': 'group_id parameter is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        events = self.get_queryset().filter(group_id=group_id)
        serializer = self.get_serializer(events, many=True)
        return Response(serializer.data)

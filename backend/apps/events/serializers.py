from rest_framework import serializers
from .models import Event, EventAttendee
from apps.accounts.serializers import UserSerializer
from apps.groups.serializers import GroupSerializer


class EventAttendeeSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = EventAttendee
        fields = ('id', 'user', 'status', 'created_at')
        read_only_fields = ('id', 'created_at')


class EventSerializer(serializers.ModelSerializer):
    owner = UserSerializer(read_only=True)
    group = GroupSerializer(read_only=True)
    attendees = EventAttendeeSerializer(many=True, read_only=True)
    
    class Meta:
        model = Event
        fields = (
            'id', 'owner', 'group', 'title', 'description', 'location',
            'start_at', 'end_at', 'all_day', 'recurrence_rule',
            'attendees', 'created_at', 'updated_at'
        )
        read_only_fields = ('id', 'owner', 'created_at', 'updated_at')


class EventCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Event
        fields = (
            'group', 'title', 'description', 'location',
            'start_at', 'end_at', 'all_day', 'recurrence_rule'
        )
    
    def validate(self, attrs):
        if attrs['start_at'] >= attrs['end_at']:
            raise serializers.ValidationError({
                'end_at': 'End time must be after start time'
            })
        return attrs
    
    def create(self, validated_data):
        validated_data['owner'] = self.context['request'].user
        event = Event.objects.create(**validated_data)
        # Add owner as attendee
        EventAttendee.objects.create(
            event=event,
            user=validated_data['owner'],
            status='accepted'
        )
        return event

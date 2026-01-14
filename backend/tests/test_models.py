"""
Tests for models
"""
from django.test import TestCase
from django.contrib.auth import get_user_model
from apps.groups.models import Group, GroupMember
from apps.events.models import Event, EventAttendee

User = get_user_model()


class GroupModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            email='test@example.com',
            username='testuser',
            password='testpass123'
        )
    
    def test_create_group(self):
        group = Group.objects.create(name='Test Group', owner=self.user)
        self.assertEqual(group.name, 'Test Group')
        self.assertEqual(group.owner, self.user)


class EventModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            email='test@example.com',
            username='testuser',
            password='testpass123'
        )
        self.group = Group.objects.create(name='Test Group', owner=self.user)
    
    def test_create_personal_event(self):
        from django.utils import timezone
        from datetime import timedelta
        
        event = Event.objects.create(
            owner=self.user,
            title='Personal Event',
            start_at=timezone.now(),
            end_at=timezone.now() + timedelta(hours=1)
        )
        self.assertIsNone(event.group)
        self.assertEqual(event.title, 'Personal Event')

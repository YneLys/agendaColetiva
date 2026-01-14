"""
Tests for WebSocket consumers
"""
from channels.testing import WebsocketCommunicator
from django.test import TestCase
from apps.events.consumers import EventConsumer


class EventConsumerTest(TestCase):
    async def test_websocket_connection(self):
        communicator = WebsocketCommunicator(
            EventConsumer.as_asgi(),
            "/ws/events/group/1/"
        )
        connected, subprotocol = await communicator.connect()
        self.assertTrue(connected)
        await communicator.disconnect()

"""
You maintain a system that sends notifications through a third-party API.
The provider enforces a strict rate limit:

Maximum 100 requests per minute.

You receive a continuous stream of Notification objects that must be sent out as soon as possible while never exceeding the rate limit.

Objective

Design a function that schedules and sends notifications efficiently, respecting the rate limit.

Pseudocode
record Notification:
    id: String
    recipient: String
    message: String

function send_notification(notification: Notification)
    # Calls external service

function process_notifications(incoming: Stream<Notification>)
    # Implement scheduling logic to ensure:
    # - At most 100 notifications are sent in any rolling 60-second window.
    # - Notifications are sent as soon as allowed.
"""

import asyncio
from dataclasses import dataclass
from datetime import datetime, timedelta
from cachetools import TTLCache


class InputCacheError(Exception):
    pass


class StrictTTLCache(TTLCache):
    def __setitem__(self, key, value, cache_setitem=TTLCache.__setitem__):
        # If cache is full and key is new, raise an error
        if key not in self and len(self) >= self.maxsize:
            raise InputCacheError("Cache max size reached — cannot insert new item.")
        return cache_setitem(self, key, value)


@dataclass
class Notification:
    id: str
    recipent: str
    message: str


class Notification_handler:
    def __init__(self, client):
        self.client = client
        self.cache = StrictTTLCache(maxsize=100, ttl=timedelta(seconds=60), timer=datetime.now)

    async def send_notification(self, notification: Notification):
        try:
            await self.client.send(notification)
        except InputCacheError:
            raise

    async def process_notification(self, notification: Notification):
        try:
            self.cache[f"notification_id: {notification.id}"] = notification.id
        except InputCacheError:
            await asyncio.sleep(1)
            await asyncio.create_task(self.process_notification(notification))
            raise
        await asyncio.create_task(self.send_notification(notification))

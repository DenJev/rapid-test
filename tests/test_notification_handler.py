from datetime import datetime, timedelta
from unittest.mock import AsyncMock, patch

import pytest
from src.application.rate_limit_api import InputCacheError, Notification, Notification_handler
from freezegun import freeze_time


async def test_notif_handler():
    client = AsyncMock()
    notif_handler = Notification_handler(client)
    for msg_id in range(0, 100):
        notif = Notification(id=msg_id, recipent="bob", message=f"message: {msg_id}")
        await notif_handler.process_notification(notif)
        client.send.assert_awaited()
        client.send.reset_mock()
    asyncio_sleep = AsyncMock()
    asyncio_sleep.side_effect = InputCacheError()
    with pytest.raises(InputCacheError):
        with patch("src.application.rate_limit_api.asyncio.sleep", asyncio_sleep):
            notif = Notification(id=112, recipent="bob", message=f"message: {112}")
            await notif_handler.process_notification(notif)


@pytest.mark.asyncio
async def test_notif_handler_freezegun():
    client = AsyncMock()

    with freeze_time(datetime.now()) as frozen_time:
        notif_handler = Notification_handler(client)

        # fill cache
        for msg_id in range(100):
            notif = Notification(id=msg_id, recipent="bob", message=f"message: {msg_id}")
            await notif_handler.process_notification(notif)
            client.send.reset_mock()

        frozen_time.move_to(datetime.now() + timedelta(seconds=59))
        asyncio_sleep = AsyncMock()
        asyncio_sleep.side_effect = InputCacheError()
        with pytest.raises(InputCacheError):
            with patch("src.application.rate_limit_api.asyncio.sleep", asyncio_sleep):
                notif = Notification(id=101, recipent="bob", message="new message")
                await notif_handler.process_notification(notif)

        # advance fake time
        frozen_time.move_to(datetime.now() + timedelta(seconds=61))

        # after advancing 61s, cache should expire
        notif = Notification(id=101, recipent="bob", message="new message")
        await notif_handler.process_notification(notif)

    client.send.assert_awaited()

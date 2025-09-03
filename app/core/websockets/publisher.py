import json
from typing import Any

from loguru import logger


class WebSocketPublisher:
    """Класс для публикации WebSocket-уведомлений через Redis Pub/Sub."""

    def __init__(self, redis_client: Any):
        self.redis_client = redis_client

    async def publish(self, channel: str, message_type: str, payload: dict):
        """
        Публикует сообщение в Redis Pub/Sub канал.
        :param channel: Имя канала (например, f"event:{event_id}")
        :param message_type: Тип сообщения (например, "participant_added", "lineup_changed")
        :param payload: Словарь с данными сообщения
        """
        message = {"type": message_type, "data": payload}
        try:
            message_str = json.dumps(message, ensure_ascii=False)
            await self.redis_client.publish(channel, message_str)
            logger.info(
                f"Опубликовано сообщение в Redis канал '{channel}': {message_type}"
            )
        except Exception as e:
            logger.error(f"Ошибка при публикации сообщения в Redis: {e}")

from typing import Literal

from pydantic import BaseModel


class IncomingMessage(BaseModel):
    sender_id: str
    text: str
    channel: Literal["whatsapp", "telegram"]


class MessageResponse(BaseModel):
    text: str
    message_count: int

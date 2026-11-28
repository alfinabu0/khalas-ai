from pydantic import BaseModel
from typing import Literal

class IncomingMessage(BaseModel):
    sender_id : str
    text: str
    channel: Literal["whatsapp", "telegram"]

class MessageResponse(BaseModel):
    text: str
    message_count : int
from pydantic import BaseModel, Field

class Sender(BaseModel):
    id: int

class Chat(BaseModel):
    id: int

class Message(BaseModel):
    message_id : int
    sender: Sender | None = Field(alias= "from", default=None)
    chat : Chat
    text: str | None = None

class Update(BaseModel):
    update_id: int
    message: Message | None = None

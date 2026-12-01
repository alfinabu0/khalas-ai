from fastapi import FastAPI

from khalas_ai.schemas import IncomingMessage, MessageResponse

app = FastAPI()


@app.get("/health")
def health_check():
    return {"status": "healthy"}


message_counts: dict[tuple[str, str], int] = {}


@app.post("/messages", response_model=MessageResponse)
def create_message(message: IncomingMessage):
    sender_identifier = (message.sender_id, message.channel)
    message_counts[sender_identifier] = message_counts.get(sender_identifier, 0) + 1
    return MessageResponse(
        text=message.text, message_count=message_counts[sender_identifier]
    )

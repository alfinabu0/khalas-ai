from fastapi.testclient import TestClient
from khalas_ai.main import app, message_counts
import pytest

client = TestClient(app)

@pytest.fixture(autouse=True)
def reset_state():

    message_counts.clear()

    yield

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_first_message_has_count_1():
    response = client.post(
        "/messages",
        json={"sender_id": "alice", "text": "hi", "channel": "telegram"},
    )
    assert response.status_code == 200
    assert response.json()["text"] == "hi"
    assert response.json()["message_count"] == 1  # status 200, and message_count == 1


def test_message_count_increments_for_same_sender():
    # post twice as alice on telegram
    response1 = client.post(
        "/messages",
        json={"sender_id": "alice", "text": "hi", "channel": "telegram"},
    )

    response2= client.post(
        "/messages",
        json={"sender_id": "alice", "text": "hello", "channel": "telegram"},
    )
    # assert the first count is 1, the second is 2
    assert response1.json()["message_count"] == 1
    assert response2.json()["message_count"] == 2

def test_channels_are_counted_separately():
    # post as alice on telegram, then as alice on whatsapp
    # what count should the whatsapp one have? why?

    response1 = client.post(
        "/messages",
        json={"sender_id": "alice", "text": "hi", "channel": "telegram"},
    )

    response2 = client.post(
        "/messages",
        json={"sender_id": "alice", "text": "hello", "channel": "whatsapp"},
    )

    # assert the first count is 1, the second is 1 (separate channel)
    assert response1.json()["message_count"] == 1
    assert response2.json()["message_count"] == 1

def test_invalid_channel_returns_422():
    response = client.post(
        "/messages",
        json={"sender_id": "alice", "text": "hi", "channel": "sms"}
    )
    assert response.status_code == 422


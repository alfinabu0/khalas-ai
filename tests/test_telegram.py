import pytest
from fastapi.testclient import TestClient

from khalas_ai.main import app

client = TestClient(app)



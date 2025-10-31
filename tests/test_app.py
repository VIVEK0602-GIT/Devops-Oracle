import sys
from pathlib import Path

# Ensure project root is on sys.path so tests can import app.py directly
root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root))

from fastapi.testclient import TestClient
from app import app


client = TestClient(app)


def test_oracle():
    resp = client.post("/oracle", json={"mood": "testy"})
    assert resp.status_code == 200
    data = resp.json()
    assert "prophecy" in data and isinstance(data["prophecy"], str)
    assert "luck" in data and isinstance(data["luck"], int)

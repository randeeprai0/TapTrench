from fastapi.testclient import TestClient

from server import app, initialize_database


client = TestClient(app)


def setup_function():
    initialize_database()


def test_laptop_page():
    response = client.get("/")
    assert response.status_code == 200
    assert "TapTrench" in response.text


def test_phone_page():
    response = client.get("/phone")
    assert response.status_code == 200
    assert "Send" in response.text
    assert "addEventListener('submit'" in response.text
    assert "fetch('/send'" in response.text
    assert "fetch('/history')" in response.text


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_history_and_send():
    response = client.post("/send", data={"text": "https://example.com"})
    assert response.status_code == 200
    assert response.json()["status"] == "success"

    history = client.get("/history")
    assert history.status_code == 200
    assert any(item["text"] == "https://example.com" for item in history.json())


def test_send_broadcasts_to_connected_laptop():
    with client.websocket_connect("/ws") as websocket:
        response = client.post("/send", data={"text": "phone message"})

        assert response.status_code == 200
        assert websocket.receive_text() == "new_item:phone message"


def test_empty_text_is_rejected():
    response = client.post("/send", data={"text": "   "})
    assert response.status_code == 422


def test_text_length_is_rejected():
    response = client.post("/send", data={"text": "x" * 10_001})
    assert response.status_code == 422

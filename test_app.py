from app import app

def test_home():
    client = app.test_client()
    response = client.grt('/')
    assert response.status_code == 200
    assert b"Hello, devOps World! V1" in response.data
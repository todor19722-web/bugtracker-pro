from app import app

def test_homepage():
    app.testing = True
    client = app.test_client()

    response = client.get("/")
    assert response.status_code == 200
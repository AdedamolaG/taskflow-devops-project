import app as taskflow


def test_homepage_loads():
    with taskflow.app.test_client() as client:
        response = client.get("/")

    assert response.status_code == 200


def test_health_endpoint():
    with taskflow.app.test_client() as client:
        response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json() == {"status": "healthy"}
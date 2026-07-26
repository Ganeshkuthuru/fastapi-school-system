import uuid


def test_register(client):

    username = "pytest_" + str(uuid.uuid4())

    response = client.post(
        "/register",
        json={
            "username": username,
            "password": "123456"
        }
    )

    print(response.json())

    assert response.status_code == 200

    data = response.json()

    assert data["code"] == 200
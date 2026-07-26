def test_login_success(client):

    response = client.post(
        "/login",
        data={
            "username": "admin",
            "password": "123456"
        }
    )

    print(response.json())

    assert response.status_code == 200

    data = response.json()

    assert "access_token" in data

    assert data["token_type"] == "bearer"


def test_login_fail(client):

    response = client.post(
        "/login",
        data={
            "username": "admin",
            "password": "wrong_password"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["message"] == "用户名或密码错误"
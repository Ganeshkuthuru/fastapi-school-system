def test_get_current_user(client):

    # 登录获取token
    login_response = client.post(
        "/login",
        data={
            "username": "admin",
            "password": "123456"
        }
    )

    token = login_response.json()["access_token"]

    response = client.get(
        "/user/me",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    print(response.json())

    assert response.status_code == 200


def test_get_current_user_without_token(client):

    response = client.get(
        "/user/me"
    )

    assert response.status_code == 401
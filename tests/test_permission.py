import uuid


def get_token(client, username, password):

    response = client.post(
        "/login",
        data={
            "username": username,
            "password": password
        }
    )

    return response.json()["access_token"]


def test_normal_user_cannot_delete(client):

    token = get_token(
        client,
        "tom",
        "123456"
    )

    response = client.delete(
        "/user/1",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    print(response.json())

    assert response.status_code == 403

    assert response.json()["message"] == "没有管理员权限"


def test_admin_can_delete_user(client):

    username = "pytest_delete_" + str(uuid.uuid4())

    register = client.post(
        "/register",
        json={
            "username": username,
            "password": "123456"
        }
    )

    print(register.json())

    assert register.status_code == 200

    user_id = register.json()["data"]["id"]

    token = get_token(
        client,
        "admin",
        "123456"
    )

    response = client.delete(
        f"/user/{user_id}",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    print(response.json())

    assert response.status_code == 200

    assert response.json()["message"] == "删除成功"
def test_get_school_list(client):

    response = client.get(
        "/school/list"
    )

    print(response.json())

    assert response.status_code == 200

    data = response.json()

    assert data["code"] == 200

    assert isinstance(
        data["data"],
        list
    )


def test_get_school_not_found(client):

    response = client.get(
        "/school/999"
    )

    print(response.json())

    assert response.status_code == 404

    assert response.json()["message"] == "学校不存在"


def get_admin_token(client):

    response = client.post(
        "/login",
        data={
            "username": "admin",
            "password": "123456"
        }
    )

    return response.json()["access_token"]


def test_create_school(client):

    token = get_admin_token(client)

    response = client.post(
        "/school",
        json={
            "name": "pytest测试大学",
            "city": "测试城市",
            "student_count": 10000
        },
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    print(response.json())

    assert response.status_code == 200

    data = response.json()

    assert data["code"] == 200

    assert data["data"]["name"] == "pytest测试大学"


def test_update_school(client):

    token = get_admin_token(client)

    # 先创建学校
    create = client.post(
        "/school",
        json={
            "name":"修改前大学",
            "city":"北京",
            "student_count":5000
        },
        headers={
            "Authorization":f"Bearer {token}"
        }
    )

    school_id = create.json()["data"]["id"]

    # 修改
    response = client.put(
        f"/school/{school_id}",
        json={
            "name":"修改后大学",
            "city":"上海",
            "student_count":8000
        },
        headers={
            "Authorization":f"Bearer {token}"
        }
    )

    print(response.json())

    assert response.status_code == 200

    assert response.json()["data"]["name"] == "修改后大学"

    def test_delete_school(client):
        token = get_admin_token(client)

        create = client.post(
            "/school",
            json={
                "name": "待删除大学",
                "city": "广州",
                "student_count": 3000
            },
            headers={
                "Authorization": f"Bearer {token}"
            }
        )

        school_id = create.json()["data"]["id"]

        response = client.delete(
            f"/school/{school_id}",
            headers={
                "Authorization": f"Bearer {token}"
            }
        )

        print(response.json())

        assert response.status_code == 200

        assert response.json()["message"] == "删除成功"


def test_delete_school(client):

    token = get_admin_token(client)

    create = client.post(
        "/school",
        json={
            "name":"待删除大学",
            "city":"广州",
            "student_count":3000
        },
        headers={
            "Authorization":f"Bearer {token}"
        }
    )

    school_id = create.json()["data"]["id"]

    response = client.delete(
        f"/school/{school_id}",
        headers={
            "Authorization":f"Bearer {token}"
        }
    )

    print(response.json())

    assert response.status_code == 200

    assert response.json()["message"] == "删除成功"
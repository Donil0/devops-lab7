def test_get_existing_user(client, existing_user):
    response = client.get(
        f"/api/v1/users/{existing_user['id']}"
    )

    assert response.status_code == 200
    assert response.json() == existing_user


def test_get_nonexistent_user(client):
    response = client.get("/api/v1/users/999999")

    assert response.status_code == 404
    assert response.json() == {"detail": "User not found"}


def test_create_user(client):
    response = client.post(
        "/api/v1/users/",
        json={"name": "Petr", "age": 20, "male": True}
    )

    assert response.status_code == 201
    assert isinstance(response.json(), int)


def test_create_invalid_user(client):
    response = client.post(
        "/api/v1/users/",
        json={"name": "Petr"}
    )

    assert response.status_code == 422


def test_update_user(client, existing_user):
    url = f"/api/v1/users/{existing_user['id']}"

    response = client.put(url, json={"name": "Kolya"})

    assert response.status_code == 204
    assert client.get(url).json()["name"] == "Kolya"


def test_delete_user(client, existing_user):
    response = client.delete(
        "/api/v1/users",
        params={"user_id": existing_user["id"]}
    )

    assert response.status_code == 204

    response = client.get(
        f"/api/v1/users/{existing_user['id']}"
    )

    assert response.status_code == 404


def test_get_users(client, existing_user):
    response = client.get("/api/v1/users/")

    assert response.status_code == 200
    assert existing_user in response.json()

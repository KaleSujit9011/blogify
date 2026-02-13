def test_user_register_and_login(client):
    # register
    response = client.post(
        "/user/",
        json={
            "name": "Test User",
            "email": "test@example.com",
            "password": "strongpassword"
        }
    )
    assert response.status_code == 201

    # login
    response = client.post(
        "/login",
        data={
            "username": "test@example.com",
            "password": "strongpassword"
        }
    )
    assert response.status_code == 200

    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"

def get_token(client):
    client.post(
        "/user/",
        json={
            "name": "Author",
            "email": "author@example.com",
            "password": "strongpassword"
        }
    )
    response = client.post(
        "/login",
        data={
            "username": "author@example.com",
            "password": "strongpassword"
        }
    )
    return response.json()["access_token"]


def test_create_blog(client):
    token = get_token(client)

    response = client.post(
        "/blogs/",
        json={
            "title": "My First Blog",
            "body": "This is a test blog"
        },
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    print("Response JSON:", response.json())  # Now this will show the REAL response
    print("Response keys:", response.json().keys())
    assert response.status_code == 201

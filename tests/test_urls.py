def test_shorten_requires_authentication(client):

    response = client.post(
        "/shorten",
        json={
            "original_url": "https://example.com"
        }
    )

    assert response.status_code == 401

def get_auth_token(client, email, password):
    """Register a user and return their JWT token."""

    register_response = client.post(
        "/register",
        json={
            "email": email,
            "password": password
        }
    )

    assert register_response.status_code == 201

    login_response = client.post(
        "/login",
        data={
            "username": email,
            "password": password
        }
    )

    assert login_response.status_code == 200

    return login_response.json()["access_token"]

def test_shorten_url(client):

    client.post(
        "/register",
        json={
            "email": "testclient1@example.com",
            "password": "password123"
        }
    )

    login_response = client.post(
        "/login",
        data={
            "username": "testclient1@example.com",
            "password": "password123"
        }
    )

    token = login_response.json()["access_token"]

    response = client.post(
        "/shorten",
        json={
            "original_url": "https://example.com"
        },
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 201


def test_my_urls(client):

    client.post(
        "/register",
        json={
            "email": "testclient1@example.com",
            "password": "password123"
        }
    )

    login_response = client.post(
        "/login",
        data={
            "username": "testclient1@example.com",
            "password": "password123"
        }
    )

    token = login_response.json()["access_token"]

    client.post(
        "/shorten",
        json={
            "original_url": "https://example.com"
        },
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    response = client.get(
        "/my-urls",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200

    urls = response.json()

    assert len(urls) == 1
    assert urls[0]["original_url"] == "https://example.com/"
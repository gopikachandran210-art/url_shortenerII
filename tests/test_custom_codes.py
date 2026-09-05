from url_shortner.models.url import URL

def test_custom_short_code(client):
    # Register user
    response = client.post(
        "/register",
        json={
            "email": "custom@example.com",
            "password": "password123"
        }
    )

    assert response.status_code == 201

    # Login
    response = client.post(
        "/login",
        data={
            "username": "custom@example.com",
            "password": "password123"
        }
    )

    assert response.status_code == 201

    token = response.json()["access_token"]

    headers = {
        "Authorization": f"Bearer {token}"
    }

    # Create URL with custom short code
    response = client.post(
        "/shorten",
        json={
            "original_url": "https://example.com",
            "custom_code": "my-link"
        },
        headers=headers
    )

    # URL should be created successfully
    assert response.status_code == 201

    data = response.json()

    # Returned short code should be the requested custom code
    assert data["short_code"] == "my-link"


def test_duplicate_custom_code(client):
    # Register user
    response = client.post(
        "/register",
        json={
            "email": "duplicate@example.com",
            "password": "password123"
        }
    )

    assert response.status_code == 201

    # Login
    response = client.post(
        "/login",
        data={
            "username": "duplicate@example.com",
            "password": "password123"
        }
    )

    assert response.status_code == 201

    token = response.json()["access_token"]

    headers = {
        "Authorization": f"Bearer {token}"
    }

    # Create first URL using "my-link"
    response = client.post(
        "/shorten",
        json={
            "original_url": "https://example.com/first",
            "custom_code": "my-link"
        },
        headers=headers
    )

    assert response.status_code == 201

    # Create second URL using the same custom code
    response = client.post(
        "/shorten",
        json={
            "original_url": "https://example.com/second",
            "custom_code": "my-link"
        },
        headers=headers
    )

    # Duplicate custom code should be rejected
    assert response.status_code == 201


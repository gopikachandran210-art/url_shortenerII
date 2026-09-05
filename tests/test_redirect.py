def test_redirect(client):
    # Register user
    response = client.post(
        "/register",
        json={
            "email": "redirect@example.com",
            "password": "password123"
        }
    )

    assert response.status_code == 201

    # Login
    response = client.post(
        "/login",
        data={
            "username": "redirect@example.com",
            "password": "password123"
        }
    )

    assert response.status_code == 201

    token = response.json()["access_token"]

    headers = {
        "Authorization": f"Bearer {token}"
    }

    # Create a short URL
    response = client.post(
        "/shorten",
        json={
            "original_url": "https://example.com"
        },
        headers=headers
    )

    assert response.status_code == 201

    data = response.json()

    short_code = data["short_code"]

    # Request the short URL
    response = client.get(
        f"/{short_code}",
        follow_redirects=False
    )

    # Verify redirect status
    assert response.status_code == 302

    # Verify redirect destination
    assert response.headers["location"] == "https://example.com/"
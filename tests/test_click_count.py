from url_shortner.models.url import URL


def test_click_count(client, db):

    # Register user
    response = client.post(
        "/register",
        json={
            "email": "clicktest@example.com",
            "password": "password123"
        }
    )

    assert response.status_code == 201

    # Login
    response = client.post(
        "/login",
        data={
            "username": "clicktest@example.com",
            "password": "password123"
        }
    )

    assert response.status_code == 201

    token = response.json()["access_token"]

    headers = {
        "Authorization": f"Bearer {token}"
    }

    # Create short URL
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

    # Check initial click count
    url_record = (
        db.query(URL)
        .filter(URL.short_code == short_code)
        .first()
    )

    assert url_record is not None
    assert url_record.click_count == 0

    # -----------------------------------------
    # First click
    # -----------------------------------------

    response = client.get(
        f"/{short_code}",
        follow_redirects=False
    )

    assert response.status_code in [301, 302, 307, 308]

    db.refresh(url_record)

    assert url_record.click_count == 1

    # -----------------------------------------
    # Second click
    # -----------------------------------------

    response = client.get(
        f"/{short_code}",
        follow_redirects=False
    )

    assert response.status_code in [301, 302, 307, 308]

    db.refresh(url_record)

    assert url_record.click_count == 2
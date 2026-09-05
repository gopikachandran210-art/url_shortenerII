def test_user_isolation(client):
    # --------------------------------------------------
    # 1. Create User 1
    # --------------------------------------------------
    client.post(
        "/register",
        json={
            "email": "user1@example.com",
            "password": "password123"
        }
    )

    # Login User 1
    response = client.post(
        "/login",
        data={
            "username": "user1@example.com",
            "password": "password123"
        }
    )

    assert response.status_code == 201

    user1_token = response.json()["access_token"]

    user1_headers = {
        "Authorization": f"Bearer {user1_token}"
    }

    # --------------------------------------------------
    # 2. User 1 creates URL 1
    # --------------------------------------------------
    response = client.post(
        "/shorten",
        json={
            "original_url": "https://example.com/user1/url1"
        },
        headers=user1_headers
    )

    assert response.status_code == 201

    url1 = response.json()

    # --------------------------------------------------
    # 3. User 1 creates URL 2
    # --------------------------------------------------
    response = client.post(
        "/shorten",
        json={
            "original_url": "https://example.com/user1/url2"
        },
        headers=user1_headers
    )

    assert response.status_code == 201

    url2 = response.json()

    # --------------------------------------------------
    # 4. Create User 2
    # --------------------------------------------------
    client.post(
        "/register",
        json={
            "email": "user2@example.com",
            "password": "password123"
        }
    )

    # Login User 2
    response = client.post(
        "/login",
        data={
            "username": "user2@example.com",
            "password": "password123"
        }
    )

    assert response.status_code == 201

    user2_token = response.json()["access_token"]

    user2_headers = {
        "Authorization": f"Bearer {user2_token}"
    }

    # --------------------------------------------------
    # 5. User 2 creates URL 3
    # --------------------------------------------------
    response = client.post(
        "/shorten",
        json={
            "original_url": "https://example.com/user2/url3"
        },
        headers=user2_headers
    )

    assert response.status_code == 201

    url3 = response.json()

    # --------------------------------------------------
    # 6. User 1 should see ONLY URL 1 and URL 2
    # --------------------------------------------------
    response = client.get(
        "/my-urls",
        headers=user1_headers
    )

    assert response.status_code == 200

    user1_urls = response.json()

    assert len(user1_urls) == 2

    # Check that User 1's URLs are present
    assert any(
        url["original_url"] == "https://example.com/user1/url1"
        for url in user1_urls
    )

    assert any(
        url["original_url"] == "https://example.com/user1/url2"
        for url in user1_urls
    )

    # Most importantly: User 2's URL must NOT appear
    assert not any(
        url["original_url"] == "https://example.com/user2/url3"
        for url in user1_urls
    )

    # --------------------------------------------------
    # 7. User 2 should see ONLY URL 3
    # --------------------------------------------------
    response = client.get(
        "/my-urls",
        headers=user2_headers
    )

    assert response.status_code == 200

    user2_urls = response.json()

    assert len(user2_urls) == 1

    assert user2_urls[0]["original_url"] == \
        "https://example.com/user2/url3"

    # User 2 must NOT see User 1's URLs
    assert not any(
        url["original_url"] == "https://example.com/user1/url1"
        for url in user2_urls
    )

    assert not any(
        url["original_url"] == "https://example.com/user1/url2"
        for url in user2_urls
    )
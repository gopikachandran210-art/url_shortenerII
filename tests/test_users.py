def test_register_user(client):

    response = client.post(
        "/register",
        json={
            "email": "testclient@example.com",
            "password": "123456789"
        }
    )
    print(response.json())
    assert response.status_code == 201

def test_duplicate_user(client):

    client.post(
        "/register",
        json={
            "email": "testclient1@example.com",
            "password": "12345"
        }
    )

    response = client.post(
        "/register",
        json={
           "email": "testclient1@example.com",
           "password": "12345"
        }
    )

    assert response.status_code == 409

def test_login(client):

    client.post(
        "/register",
        json={
            "email": "testclient1@example.com",
            "password": "password123"
        }
    )

    response = client.post(
        "/login",
        data={
            "username": "testclient1@example.com",
            "password": "password123"
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert "access_token" in data
    assert data["token_type"] == "bearer"

def test_invalid_login(client):

    client.post(
        "/register",
        json={
            "email": "testclient1@example.com",
            "password": "password123"
        }
    )

    response = client.post(
        "/login",
        data={
            "username": "testclient1@example.com",
            "password": "wrongpassword"
        }
    )

    assert response.status_code == 401
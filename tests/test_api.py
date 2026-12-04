def create_user(client, name="Test User", email="test@example.com"):
    response = client.post("/users", json={"name": name, "email": email})
    assert response.status_code == 201
    return response.json()


def test_create_and_get_user(client):
    user = create_user(client)

    assert client.get("/users").json()[0]["email"] == "test@example.com"
    assert client.get(f"/users/{user['id']}").json() == user
    assert client.get("/users/999").status_code == 404


def test_user_validation_and_duplicate_email(client):
    assert client.post("/users", json={"name": "A", "email": "bad"}).status_code == 422
    create_user(client)
    assert client.post(
        "/users", json={"name": "Other User", "email": "test@example.com"}
    ).status_code == 422


def test_ticket_crud_filters_and_pagination(client):
    user = create_user(client)
    payload = {
        "title": "Test ticket",
        "description": "Test description",
        "priority": "High",
        "user_id": user["id"],
    }
    created = client.post("/tickets", json=payload)
    assert created.status_code == 201
    ticket = created.json()

    assert client.get("/tickets").json()[0] == ticket
    assert client.get("/tickets?status=Open&priority=High&limit=1&offset=0").json() == [
        ticket
    ]
    assert client.get("/tickets?status=Closed").json() == []
    assert client.get("/tickets?limit=101").status_code == 422

    updated = client.patch(
        f"/tickets/{ticket['id']}",
        json={"status": "InProgress", "priority": "Low"},
    )
    assert updated.status_code == 200
    assert updated.json()["status"] == "InProgress"
    assert updated.json()["priority"] == "Low"

    assert client.patch(f"/tickets/{ticket['id']}", json={}).status_code == 422
    assert client.get(f"/tickets/{ticket['id']}").json() == updated.json()
    assert client.delete(f"/tickets/{ticket['id']}").status_code == 204
    assert client.get(f"/tickets/{ticket['id']}").status_code == 404
    assert client.patch("/tickets/999", json={"title": "Updated"}).status_code == 404
    assert client.delete("/tickets/999").status_code == 404


def test_create_ticket_requires_existing_user(client):
    response = client.post(
        "/tickets",
        json={
            "title": "Missing user",
            "description": "Test",
            "priority": "Low",
            "user_id": 999,
        },
    )
    assert response.status_code == 422


def test_comments(client):
    user = create_user(client)
    ticket = client.post(
        "/tickets",
        json={
            "title": "Comment ticket",
            "description": "Test",
            "priority": "Medium",
            "user_id": user["id"],
        },
    ).json()

    assert client.get(f"/tickets/{ticket['id']}/comments").json() == []
    created = client.post(
        f"/tickets/{ticket['id']}/comments",
        json={"user_id": user["id"], "content": "A test comment"},
    )
    assert created.status_code == 201
    assert client.get(f"/tickets/{ticket['id']}/comments").json()[0] == created.json()

    assert client.post(
        "/tickets/999/comments",
        json={"user_id": user["id"], "content": "Missing ticket"},
    ).status_code == 404
    assert client.get("/tickets/999/comments").status_code == 404
    assert client.post(
        f"/tickets/{ticket['id']}/comments",
        json={"user_id": 999, "content": "Missing user"},
    ).status_code == 422


def test_comment_validation(client):
    user = create_user(client)
    ticket = client.post(
        "/tickets",
        json={
            "title": "Comment ticket",
            "description": "Test",
            "priority": "Medium",
            "user_id": user["id"],
        },
    ).json()
    assert client.post(
        f"/tickets/{ticket['id']}/comments",
        json={"user_id": user["id"], "content": ""},
    ).status_code == 422

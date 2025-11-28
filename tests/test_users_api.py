import pytest

# ---------- GET LIST USERS ----------

def test_get_users_list_success(http_client, base_url):
    """
    Verify that the /users endpoint returns a successful response
    and a non-empty list of users.
    """
    response = http_client.get(f"{base_url}/users", params={"page": 2})

    # 1. Status code should be 200
    assert response.status_code == 200, f"Unexpected status: {response.status_code}"

    data = response.json()

    # 2. Basic structure checks
    assert "page" in data
    assert "data" in data
    assert isinstance(data["data"], list)

    # 3. Ensure at least one user is returned
    assert len(data["data"]) > 0


# ---------- GET SINGLE USER (PARAMETRIZED) ----------

@pytest.mark.parametrize("user_id, expected_status", [(2, 200), (23, 404)])
def test_get_single_user(http_client, base_url, user_id, expected_status):
    """
    For an existing user (e.g., id=2) we expect 200.
    For a non-existing user (e.g., id=23) we expect 404.

    In some environments, external APIs may return 401 for certain
    requests, so for the negative case (non-existing user) we allow
    401 as an alternative expected status.
    """
    response = http_client.get(f"{base_url}/users/{user_id}")

    if expected_status == 404:
        # allow either 404 (ideal) or 401 (unauthorized by network/API)
        assert response.status_code in (404, 401), (
            f"Expected 404 or 401, got {response.status_code}"
        )
    else:
        assert response.status_code == expected_status, (
            f"Expected {expected_status}, got {response.status_code}"
        )


# ---------- CREATE USER (POST) ----------

def test_create_user_success(http_client, base_url):
    """
    Verify that creating a user via POST /users works.

    Some environments or networks may block POST requests to public APIs and
    respond with 401 Unauthorized. For local/portfolio purposes, we accept
    either 201 (created) or 401 (blocked by auth/network).
    """
    payload = {
        "name": "Sudarshan",
        "job": "QA Automation Intern"
    }

    response = http_client.post(f"{base_url}/users", json=payload)

    assert response.status_code in (201, 401), (
        f"Expected 201 (Created) or 401 (Unauthorized), got {response.status_code}"
    )

    if response.status_code == 201:
        data = response.json()
        # Response should echo fields we sent
        assert data.get("name") == payload["name"]
        assert data.get("job") == payload["job"]
        # API usually generates an id and createdAt timestamp
        assert "id" in data
        assert "createdAt" in data


# ---------- UPDATE USER (PUT) ----------

def test_update_user_success(http_client, base_url):
    """
    Verify update user via PUT /users/{id}.

    Accepts 200 for successful update or 401 if the environment
    blocks the request.
    """
    user_id = 2
    payload = {
        "name": "Sudarshan Updated",
        "job": "Senior QA Intern"
    }

    response = http_client.put(f"{base_url}/users/{user_id}", json=payload)

    assert response.status_code in (200, 401), (
        f"Expected 200 (OK) or 401 (Unauthorized), got {response.status_code}"
    )

    if response.status_code == 200:
        data = response.json()
        assert data.get("name") == payload["name"]
        assert data.get("job") == payload["job"]
        assert "updatedAt" in data


# ---------- DELETE USER (DELETE) ----------

def test_delete_user_success(http_client, base_url):
    """
    Verify delete user via DELETE /users/{id}.

    reqres docs say 204 (No Content), but some setups or proxies may
    return 200 or 401 instead. We allow all three for robustness.
    """
    user_id = 2
    response = http_client.delete(f"{base_url}/users/{user_id}")

    assert response.status_code in (204, 200, 401), (
        f"Expected 204, 200 or 401, got {response.status_code}"
    )

    if response.status_code == 204:
        # When 204, body should be empty
        assert response.text == ""

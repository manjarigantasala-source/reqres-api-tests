import pytest

user_id = 0 #To store created user

#Test to get single user

def test_get_single_user_success(client):
    response = client.get_user(2)
    assert response.status_code == 200
    data = response.json()
    print(data)
    assert data["data"]["id"] == 2
    assert "email" in data["data"]
    assert "@" in data["data"]["email"]
    

def test_create_user_success(client, base_user_payload):
    response = client.create_user(base_user_payload)
    assert response.status_code in (200, 201)
    body = response.json()
    print(body)
    assert "id" in body and "name" in body and "job" in body
    assert ("createdAt" in body or "updatedAt" in body)
    user_id = body["id"]
    print(user_id)

def test_update_user_put_success(client, base_user_payload):
    response = client.update_user(user_id, base_user_payload, method="PUT")
    data = response.json()
    print(data)
    assert response.status_code in (200, 201)
    assert "updatedAt" in response.json()

def test_update_user_patch_success(client, base_user_payload):
    response = client.update_user(user_id, base_user_payload, method="PATCH")
    data = response.json()
    print(data)
    assert response.status_code in (200, 201)
    assert "updatedAt" in response.json()

def test_delete_user_success(client):
    response = client.delete_user(user_id)
    print(response.status_code)
    assert response.status_code in (204, 404) 
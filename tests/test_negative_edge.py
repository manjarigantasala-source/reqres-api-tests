import pytest

@pytest.mark.parametrize("user_id", [23, 99999])
def test_get_user_not_found(client, user_id):
    response = client.get_user(user_id)
    body = response.json()
    print(body)
    assert response.status_code == 404

def test_create_user_with_extra_fields(client, base_user_payload):
    payload = {**base_user_payload, "extra": "field", "version": 1}
    print(payload)
    response = client.create_user(payload)
    assert response.status_code in (200, 201)
    body = response.json()
    print(body)
    assert "id" in body and ("createdAt" in body or "updatedAt" in body)

def test_delete_user_twice(client):
    first = client.delete_user(2)
    assert first.status_code in (204, 404)
    second = client.delete_user(2)
    assert second.status_code in (204, 404)

import pytest

def test_list_users_pagination(client):
    response = client.list_users(page=2, per_page=2)
    assert response.status_code == 200
    body = response.json()
    print(body)
    assert body.get("page") == 2
    assert body.get("per_page") == 2
    assert isinstance(body.get("data", []), list)
    assert "total" in body and "total_pages" in body

def test_pagination_out_of_range_returns_empty(client):
    response = client.list_users(page=300000, per_page=2)
    body = response.json()
    print(body)
    assert response.status_code == 200
    assert len(response.json().get("data", [])) == 0

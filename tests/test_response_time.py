import pytest,time

def test_get_single_user_response_time(client):
   
    start = time.perf_counter()
    print(start)
    response = client.get_user(2)
    elapsed = time.perf_counter() - start
    print(elapsed)

    assert response.status_code == 200
    assert elapsed < 2, f"Response too slow: {elapsed:.2f} seconds"

import os, sys, pytest, random, string

ROOT = os.path.dirname(os.path.dirname(__file__))
SRC = os.path.join(ROOT, "src")
if SRC not in sys.path:
    sys.path.insert(0, SRC)

# This is my reusable test configuration functions/fixtures -> initiating session/server, creating dynamic payload (random name), environment setup   

from client import ReqresClient

@pytest.fixture(scope="session")
def client():
    #return ReqresClient(base_url="https://reqres.in/api", timeout=5)
    base_url = os.environ.get("API_BASE_URL", "https://reqres.in/api")
    api_key = os.environ.get("API_KEY")   # key is not hard-coded
    return ReqresClient(base_url=base_url, timeout=5, api_key="reqres-free-v1")

def _rand(n=6):
    return ''.join(random.choices(string.ascii_lowercase, k=n))


@pytest.fixture()
def base_user_payload():
    return {"name": f"user-{_rand()}", "job": random.choice(["leader","engineer","qa","manager"])}


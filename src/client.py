import requests,os

#This is my API Client. I have encapsulated all basic functionalities -> Base URL, timeout, session headers, authentication
#Ensuring reusability, other parts of my code just import and use this Client, instead of repeating

# This is my wrapper class for URLs/headers/timeout

class ReqresClient:
    def __init__(self, base_url="https://reqres.in/api", timeout=5, api_key=None):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({"Content-Type": "application/json"})

         # IMPORTANT: ignore system/env proxies that can inject auth
        self.session.trust_env = True

        # add API key if available
        if api_key is None:
            api_key = os.environ.get("API_KEY")   # safe: read from env variable

        if api_key:
            # Adjust header name to what your API requires
            self.session.headers.update({"x-api-key": api_key})


# This method builds my query parameters (page,per_page) and sends a paginated GET request 

    def list_users(self, page=None, per_page=None):
        params = {}
        if page is not None:
            params["page"] = page
        if per_page is not None:
            params["per_page"] = per_page

        response = self.session.get(f"{self.base_url}/users", params=params, timeout=self.timeout)
        return response
    

#  To GET single user 

    def get_user(self, user_id: int):
        response = self.session.get(f"{self.base_url}/users/{user_id}", timeout=self.timeout)
        return response

# To CREATE an user

    def create_user(self, payload: dict):
        try:
            response = self.session.post(f"{self.base_url}/users", json=payload, timeout=self.timeout)
            return response
        except Exception as e:
            return None

# To UPDATE an user. Based on type of method (PUT/PATCH) respective response is returned.

    def update_user(self, user_id: int, payload: dict, method="PUT"):
        method = method.upper()
        if method == "PUT":
            return self.session.put(f"{self.base_url}/users/{user_id}", json=payload, timeout=self.timeout)
        else:
            return self.session.patch(f"{self.base_url}/users/{user_id}", json=payload, timeout=self.timeout)

# To DELETE an user

    def delete_user(self, user_id: int):
        return self.session.delete(f"{self.base_url}/users/{user_id}", timeout=self.timeout)

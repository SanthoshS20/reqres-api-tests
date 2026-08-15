from core import APIClient

class UserAPI:
    def __init__(self, client: APIClient):
        self.client = client

    def list_users(self, page=None):
        params = {"page": page} if page is not None else None
        return self.client.make_api_request("GET", "/users", params=params)

    def get_user(self, user_id):
        return self.client.make_api_request("GET", f"/users/{user_id}")

    def create_user(self, payload):
        return self.client.make_api_request("POST", "/users", json=payload)

    def update_user_put(self, user_id, payload):
        return self.client.make_api_request("PUT", f"/users/{user_id}", json=payload)

    def update_user_patch(self, user_id, payload):
        return self.client.make_api_request("PATCH", f"/users/{user_id}", json=payload)

    def delete_user(self, user_id):
        return self.client.make_api_request("DELETE", f"/users/{user_id}")
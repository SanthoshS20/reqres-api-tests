import requests

class APIClient:

    def __init__(self, base_url, timeout=10):
        self.base_url = base_url
        self.timeout = timeout
        self.session = requests.Session()
        self.header_name = "x-api-key"
        self.session.headers.update({"Content-Type": "application/json"})

    def add_token(self, api_key):
        if not api_key:
            raise ValueError("api_key must be a non-empty string")
        self.session.headers.update({self.header_name: api_key})

    def make_api_request(self, method, endpoint, **kwargs):
        url = f"{self.base_url}{endpoint}"
        kwargs.setdefault("timeout", self.timeout)
        return self.session.request(method, url, **kwargs)
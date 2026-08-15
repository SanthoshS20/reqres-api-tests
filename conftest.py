import os, pytest
from dotenv import load_dotenv
from core.APIClient import APIClient
from api.user_api import UserAPI
from datetime import datetime
load_dotenv()

BASE_URL = os.environ.get("REQRES_BASE_URL", "https://reqres.in/api")
API_KEY = os.environ.get("REQRES_API_KEY")
REQUEST_TIMEOUT = 10

@pytest.fixture(scope="session")
def api_client():
    client = APIClient(BASE_URL, timeout=REQUEST_TIMEOUT)
    client.add_token(API_KEY)
    return client


@pytest.fixture(scope="session")
def users_api(api_client):
    return UserAPI(api_client)


@pytest.fixture
def new_user_payload():
    return {"name": f"QA Tester {int(datetime.now().timestamp())}", "job": "Software Test Engineer"}

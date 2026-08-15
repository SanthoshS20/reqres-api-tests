# reqres-api-tests

Simple pytest suite for testing the ReqRes users API (https://reqres.in).
Covers create, read, update and delete on /api/users, plus a few negative
cases like 404s and deleting a user that doesn't exist.

## Structure

- `core/APIClient.py` - basic wrapper around requests.Session, handles the
  base url, timeout and the x-api-key header
- `api/user_api.py` - UserAPI class, one method per users endpoint
  (list_users, get_user, create_user, update_user_put, update_user_patch,
  delete_user)
- `conftest.py` - pytest fixtures (api_client, users_api, new_user_payload)
- `tests/` - one file per action: test_create_user.py, test_read_user.py,
  test_update_user.py, test_delete_user.py

## Setup

Need Python 3.9+ and a ReqRes API key - Get a free key here: https://app.reqres.in/

```
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Create a .env file in the root with the below format

```
REQRES_API_KEY=your_key_here
```


## Running

```
pytest -v
```

or run a specific file/test:

```
pytest -v tests/test_update_user.py
```

class TestCreateUser:
    def test_create_user_returns_201(self, users_api, new_user_payload):
        response = users_api.create_user(new_user_payload)
        body = response.json()
        assert response.status_code == 201
        assert body["name"] == new_user_payload["name"]
        assert body["job"] == new_user_payload["job"]
        assert "createdAt" in body, "Response should include a createdAt timestamp"

    def test_create_user_with_empty_payload(self, users_api):
        response = users_api.create_user({})
        assert response.status_code == 201
        body = response.json()
        assert "id" in body


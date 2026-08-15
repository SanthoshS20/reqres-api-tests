class TestReadUser:
    def test_get_single_existing_user(self, users_api):
        response = users_api.get_user(2)
        body = response.json()

        assert response.status_code == 200
        assert body["data"]["id"] == 2
        assert "email" in body["data"]
        assert "first_name" in body["data"]
        assert "last_name" in body["data"]

    def test_get_user_not_found(self, users_api):
        response = users_api.get_user(23)
        assert response.status_code == 404
        assert response.json() == {}

    def test_list_users_returns_consistent_schema(self, users_api):
        response = users_api.list_users(page=1)
        body = response.json()

        required_fields = {"id", "email", "first_name", "last_name", "avatar"}
        for user in body["data"]:
            assert required_fields.issubset(user.keys())


class TestUpdateUser:
    def test_put_full_update(self, users_api):
        payload = {"name": "raj", "job": "Finance work"}
        response = users_api.update_user_put(2, payload)
        body = response.json()

        assert response.status_code == 200
        assert body["name"] == payload["name"]
        assert body["job"] == payload["job"]
        assert "updatedAt" in body

    def test_patch_partial_update(self, users_api):
        payload = {"job": "Principal Test Engineer"}
        response = users_api.update_user_patch(2, payload)
        body = response.json()

        assert response.status_code == 200
        assert body["job"] == payload["job"]
        assert "updatedAt" in body

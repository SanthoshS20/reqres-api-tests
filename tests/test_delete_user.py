class TestDeleteUser:
    def test_delete_existing_user(self, users_api):
        response = users_api.delete_user(2)
        assert response.status_code == 204
        assert response.text == ""

    def test_delete_nonexistent_user(self, users_api):
        response = users_api.delete_user(999999)
        assert response.status_code == 204

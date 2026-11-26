
import allure
from helpers.api_client import ApiClient

api = ApiClient()


@allure.feature("Создание пользователя")
class TestCreateUser:

    @allure.title("Создать уникального пользователя")
    def test_create_unique_user(self, user_data, user_cleanup):
        response = api.create_user(user_data)
        data = response.json()

        token = data.get("accessToken")
        if token:
            user_cleanup(token)

        assert response.status_code == 200
        assert data.get("success") is True
        assert "accessToken" in data

    @allure.title("Создать пользователя, который уже зарегистрирован")
    def test_create_existing_user(self, created_user, user_data):
        response = api.create_user(user_data)

        assert response.status_code == 403
        assert response.json().get("message") == "User already exists"

    @allure.title("Создать пользователя без обязательного поля (password)")
    def test_create_user_missing_field(self, user_data):
        del user_data["password"]

        response = api.create_user(user_data)

        assert response.status_code == 403
        assert response.json().get("message") == "Email, password and name are required fields"

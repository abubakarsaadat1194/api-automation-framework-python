from services.user_service import UserService


def test_login_success():

    response = UserService.login()

    assert response.status_code == 200

    data = response.json()

    assert "token" in data
    assert data["token"] is not None
    assert isinstance(data["token"], str)
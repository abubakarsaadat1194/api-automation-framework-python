from services.user_service import UserService


def test_auth_token():

    response = UserService.create_token()
    assert response.status_code == 200
    data = response.json()
    assert "token" in data
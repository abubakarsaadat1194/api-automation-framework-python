from services.user_service import UserService


def test_get_user():

    response = UserService.get_user(1)

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == 1
from services.user_service import UserService


def test_delete_user():

    response = UserService.delete_user(1)

    assert response.status_code == 200
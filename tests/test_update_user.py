from services.user_service import UserService


def test_update_user(payload):

    user_id = 1

    payload["age"] = 40

    response = UserService.update_user(
        user_id,
        payload
    )

    assert response.status_code == 200
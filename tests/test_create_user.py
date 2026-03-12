from services.user_service import UserService


def test_create_user(payload):

    response = UserService.create_user(payload)

    assert response.status_code == 201

    data = response.json()

    assert "id" in data
    assert data["firstName"] == payload["firstName"]
    assert data["lastName"] == payload["lastName"]
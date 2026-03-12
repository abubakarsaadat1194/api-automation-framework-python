from clients.api_client import APIClient


class UserService:

    @staticmethod
    def get_user(user_id):

        return APIClient.get(f"/users/{user_id}")


    @staticmethod
    def create_user(payload):

        return APIClient.post("/users/add", payload)


    @staticmethod
    def update_user(user_id, payload):

        return APIClient.put(f"/users/{user_id}", payload)


    @staticmethod
    def delete_user(user_id):

        return APIClient.delete(f"/users/{user_id}")
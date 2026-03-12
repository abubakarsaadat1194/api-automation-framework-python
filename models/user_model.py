from dataclasses import dataclass


@dataclass
class User:

    id: int
    firstName: str
    lastName: str
    age: int

    @classmethod
    def from_json(cls, data):

        return cls(
            id=data.get("id"),
            firstName=data.get("firstName"),
            lastName=data.get("lastName"),
            age=data.get("age"),
        )
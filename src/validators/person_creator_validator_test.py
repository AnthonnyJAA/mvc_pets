from .person_creator_validator import person_creator_validator


class MockRequest:
    def __init__(self, body) -> None:
        self.body = body


def test_person_creator_validator():
    request = MockRequest(body={
        "first_name": "Anthonny",
        "last_name": "Alves",
        "age": 26,
        "pet_id": 5
    })

    person_creator_validator(request)  # Should not raise any exception
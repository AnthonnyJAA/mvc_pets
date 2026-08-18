from src.models.sqlite.entities.pets import PetsTable
from .pet_lister_controller import PetListerController

class MockPetsRepository:
    def list_pets(self):
        return [
            PetsTable(name= "flufy", type="Cat", id = 4),
            PetsTable(name= "Acerola", type="Dog", id = 5),
        ]

def test_list_pets():
    controller = PetListerController(MockPetsRepository())
    reponse = controller.list()

    expected_response = {
        "data": {
            "type": "Pets",
            "count": 2,
            "attributes": [
                {"name": "flufy", "id": 4},
                {"name": "Acerola", "id": 5}
            ]
        }
    }

    assert reponse == expected_response
import pytest
from src.models.sqlite.settings.connection import db_connection_handler
from .pets_repositories import PetsRepository
from .people_repository import PeopleRepository

# db_connection_handler.connect_to_db() #Chamando o método connect_to_db() da instância db_connection_handler para criar a engine de conexão com o banco de dados


@pytest.mark.skip(reason="Interacao com o banco de dados")
def test_list_pets():
    repo = PetsRepository(db_connection_handler) #Criando uma instância da classe PetsRepository passando a instância db_connection_handler como parâmetro
    response = repo.list_pets() #Chamando o método list_pets() da instância repo para buscar todos os registros da tabela PetsTable
    print(response) #Imprimindo a lista de registros encontrados

@pytest.mark.skip(reason="Interacao com o banco de dados")
def test_delete_pet():
    name = 'Cobra'
    repo = PetsRepository(db_connection_handler)
    repo.delete_pet(name)

@pytest.mark.skip(reason="Interacao com o banco de dados")
def test_insert_person():
    first_name = 'Test Name'
    last_name = 'Test Last'
    age = 26
    pet_id = 2

    repo = PeopleRepository(db_connection_handler)
    repo.insert_person(first_name, last_name, age, pet_id)

@pytest.mark.skip(reason="Interacao com o banco de dados")
def test_get_person():
    person_id = 1

    repo = PeopleRepository(db_connection_handler)
    response = repo.get_person(person_id)
    print()
    print(response)
    print(response.pet_name)
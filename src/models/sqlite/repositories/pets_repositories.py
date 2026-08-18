from typing import List
from src.models.sqlite.entities.pets import PetsTable
from sqlalchemy.orm.exc import NoResultFound
from src.models.sqlite.interfaces.pets_repositories import PetsRepositoryInterfaces

class PetsRepository(PetsRepositoryInterfaces):
    def __init__(self, db_connection) -> None:
        self.__db_connection = db_connection

    def list_pets(self) -> List[PetsTable]:
        with self.__db_connection as database:
            try:
                pets = database.session.query(PetsTable).all() #Indicando que queremos buscar todos os registros da tabela PetsTable
                return pets #Retornando a lista de registros encontrados
            except NoResultFound:
                return [] #Retornando uma lista vazia caso não haja registros encontrados


    def delete_pets(self, name: str) -> None:
        with self.__db_connection as database: #Abrindo uma sessão de conexão com o banco de dados usando o gerenciador de contexto "with" para garantir que a sessão seja fechada corretamente após a execução do bloco de código

            try: 
                (
                    database.session
                    .query(PetsTable)
                    .filter(PetsTable.name == name)
                    .delete()
                )#Faz uma requisicao no bd, filtrando pelo nome, caso exista no banco de dados, DELETE
                database.session.commit()
                
            except Exception as exception: #
                database.session.rollback()
                raise exception

#PetsRepository(db_connection_handler)
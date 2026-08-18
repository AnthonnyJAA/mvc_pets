#Criar uma engine de conexão com o banco de dados SQLite
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

class DBConnectionHandler:
    def __init__(self) -> None:
        self.__connection_string = 'sqlite:///storage.db'
        self.__engine = None
        self.session = None

    def connect_to_db(self): #Método para criar a engine de conexão com o banco de dados
        self.__engine = create_engine(self.__connection_string)

    def get_engine(self): #Método para retornar a engine de conexão com o banco de dados
        return self.__engine
    
    def __enter__(self):
        session_maker = sessionmaker()
        self.session = session_maker(bind=self.__engine)  # Criar uma sessão de conexão com o banco de dados
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        if self.session:
            self.session.close()  # Fechar a sessão de conexão com o banco de dados

    
db_connection_handler = DBConnectionHandler() #Instância da classe DBConnectionHandler
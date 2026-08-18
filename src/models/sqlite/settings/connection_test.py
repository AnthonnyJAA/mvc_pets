# Teste para a classe DBConnectionHandler
import pytest
from sqlalchemy.engine import Engine
from .connection import db_connection_handler

@pytest.mark.skip(reason="Este teste é apenas um exemplo e não será executado automaticamente.")
def test_connect_to_db():
    assert db_connection_handler.get_engine() is None  # Antes de conectar, a engine deve ser None

    db_connection_handler.connect_to_db()  # Conectar ao banco de dados
    db_engine = db_connection_handler.get_engine()  # Obter a engine de conexão

    assert db_engine is not None  # Após conectar, a engine não deve ser None
    assert isinstance(db_engine, Engine)  # A engine deve ser uma instância de sqlalchemy.engine.Engine
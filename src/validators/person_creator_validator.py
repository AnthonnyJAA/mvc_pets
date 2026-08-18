from pydantic import BaseModel, constr, ValidationError #Usado para validar os dados de entrada no http request
from src.views.http_types.http_request import HttpRequest
from src.errors.error_types.http_unprocessable_entity import HttpUnprocessableEntityError

def person_creator_validator(http_request: HttpRequest) -> None:

    class BodyData(BaseModel):
        first_name: constr(min_length=1, max_length=100) # type: ignore
        last_name: constr(min_length=1, max_length=100) # type: ignore
        age: int
        pet_id: int

    try:
        BodyData(**http_request.body) #Desempacota os dados do body do http request e valida com o pydantic
    except ValidationError as e:
        raise HttpUnprocessableEntityError(e.errors()) from e #Retorna um erro 422 com os detalhes do erro de validação
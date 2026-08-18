from unittest.mock import MagicMock
from src.views.http_types.http_request import HttpRequest
from src.views.http_types.http_response import HttpResponse
from src.views.person_creator_view import PersonCreatorView


def test_handle_person_creator_view_success():
    # 1. ARRANGE (Preparação)
    # Criamos um mock do Controller
    mock_controller = MagicMock()
    
    # Definimos o retorno que o controller deve entregar ao ser chamado
    mock_response = {
        'data': {
            'type': 'Person',
            'count': 1,
            'attributes': {
                'first_name': 'Anthony',
                'last_name': 'Alves',
                'age': 25,
                'pet_id': 2
            }
        }
    }
    mock_controller.create.return_value = mock_response

    # Instanciamos a View passando o Controller mockado
    view = PersonCreatorView(controller=mock_controller)

    # Simulamos a requisição HTTP de entrada
    request_body = {
        'first_name': 'Anthony',
        'last_name': 'Alves',
        'age': 25,
        'pet_id': 2
    }
    http_request = HttpRequest(body=request_body)

    # 2. ACT (Ação)
    response = view.handle(http_request)

    # 3. ASSERT (Verificações)
    # Garante que o método .create() do controller foi chamado exatamente 1 vez e com o body correto
    mock_controller.create.assert_called_once_with(request_body)

    # Garante que o retorno é uma instância de HttpResponse
    assert isinstance(response, HttpResponse)
    
    # Garante que o status code é 201
    assert response.status_code == 201
    
    # Garante que o body do HttpResponse é exatamente a resposta retornada pelo Controller
    assert response.body == mock_response
def test_read_root_route(client):
    """
    Testa se a rota principal ('/') está funcionando corretamente.

    Deve retornar:
    - Status code 200
    - Mensagem de boas-vindas correta
    """
    response = client.get("/")

    # Verifica se o status code da resposta é 200 (OK)
    assert response.status_code == 200

    # Verifica se a mensagem de boas-vindas está correta
    expected_message = {"message": "Welcome to the Tech Challenge FIAP - Oficina Mecânica API!"}
    assert response.json() == expected_message


def test_cors_headers(client):
    """
    Testa se os cabeçalhos CORS estão configurados corretamente.
    """
    response = client.options("/", headers={"Origin": "http://test.com"})

    # Verifica se os cabeçalhos CORS estão presentes
    assert response.headers["access-control-allow-origin"] == "*"
    assert "GET" in response.headers["allow"]

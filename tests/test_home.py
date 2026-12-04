"""Pruebas de humo de la ruta principal."""


def test_home_devuelve_200(client):
    response = client.get("/")
    assert response.status_code == 200


def test_home_muestra_el_titulo(client):
    response = client.get("/")
    assert b"Plantilla WebApp" in response.data


def test_ruta_inexistente_devuelve_404(client):
    assert client.get("/ruta-inexistente").status_code == 404

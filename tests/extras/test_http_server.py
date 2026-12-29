import requests

from yellowbox.extras.http_server import HttpService


def test_http_service():
    with HttpService().start() as service, service.patch_route("GET", "/hello", "world"):
        response = requests.get(service.local_url + "/hello", timeout=5)
    assert response.status_code == 200
    assert response.text == "world"

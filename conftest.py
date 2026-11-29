import pytest

from utils.api import SelfcatAPI
from utils.data import new_order_payload


def pytest_addoption(parser):
    parser.addoption(
        "--base-url",
        action="store",
        default="https://CHANGE-ME.serverhub.praktikum-services.ru",
        help="адрес тестового стенда, меняется при каждом передеплое",
    )


@pytest.fixture(scope="session")
def base_url(request):
    return request.config.getoption("--base-url")


@pytest.fixture(scope="session")
def api(base_url):
    return SelfcatAPI(base_url)


@pytest.fixture()
def created_track(api):
    # предусловие: создаём заказ, чтобы было что запрашивать по треку
    # проверок здесь нет намеренно: создание заказа проверяется своим тестом
    # в create_order_test.py, а здесь просто получаем номер
    response = api.create_order(new_order_payload())
    return response.json()["track"]
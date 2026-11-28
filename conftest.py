import pytest

from utils.api import SelfcatAPI


def pytest_addoption(parser):
    parser.addoption(
        "--base-url",
        action="store",
        default="https://CHANGE-ME.serverhub.praktikum-services.ru",
        help="адрес тестового стенда — меняется при каждом передеплое",
    )


@pytest.fixture(scope="session")
def base_url(request) -> str:
    return request.config.getoption("--base-url")


@pytest.fixture(scope="session")
def api(base_url) -> SelfcatAPI:
    return SelfcatAPI(base_url)

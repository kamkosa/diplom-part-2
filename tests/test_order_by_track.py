# Камко Светлана, 50-я когорта, проект "Яндекс Самокат"
# автотест: создаём заказ, потом получаем его по номеру трека
# шаги: создать заказ -> сохранить track -> запрос по треку -> ждём 200

import pytest

from utils.data import new_order_payload


@pytest.fixture()
def track(api):
    # шаги 1-2: создаём заказ и забираем у него номер трека
    response = api.create_order(new_order_payload())
    assert response.status_code == 201, f"заказ не создан: {response.text}"
    return response.json()["track"]


def test_created_order_is_available_by_track(api, track):
    # шаги 3-4
    response = api.get_order_by_track(track)
    assert response.status_code == 200, f"заказ по треку {track} не вернулся: {response.text}"


def test_order_data_by_track_matches_created(api, track):
    # дополнительно к коду ответа смотрим сами данные
    order = api.get_order_by_track(track).json()["order"]
    assert order["track"] == int(track)
    assert order["firstName"] == "Анна"
    assert order["address"] == "ул. Ленина, 5"
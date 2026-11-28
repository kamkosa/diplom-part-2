"""Автотест сценария: клиент создаёт заказ, затем данные заказа получают по номеру трека.

Шаги (по заданию):
1. Выполнить запрос на создание заказа.
2. Сохранить номер трека заказа.
3. Выполнить запрос на получение заказа по треку заказа.
4. Проверить, что код ответа равен 200.
"""
import pytest

from utils.data import new_order_payload


@pytest.fixture()
def track(api):
    """Шаги 1-2: создаём заказ и сохраняем его трек."""
    response = api.create_order(new_order_payload())
    assert response.status_code == 201, (
        f"заказ не создан: {response.status_code} {response.text}"
    )
    created = response.json()
    assert "track" in created, f"в ответе нет номера трека: {created}"
    return created["track"]


def test_created_order_is_available_by_track(api, track):
    """Шаги 3-4: получаем заказ по треку, ожидаем 200."""
    response = api.get_order_by_track(track)
    assert response.status_code == 200, (
        f"заказ по треку {track} не вернулся: {response.status_code} {response.text}"
    )


def test_order_data_by_track_matches_created(api, track):
    """Дополнительно к обязательной проверке кода ответа: данные заказа соответствуют отправленным."""
    order = api.get_order_by_track(track).json()["order"]
    assert order["track"] == int(track), f"в ответе другой трек: {order['track']}"
    assert order["address"] == "ул. Ленина, 5"
    assert order["firstName"] == "Анна"

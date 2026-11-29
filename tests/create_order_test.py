# Камко Светлана, 50-я когорта, проект "Яндекс Самокат"
# создание заказа: один тест - одна проверка

import pytest

from utils.data import new_order_payload


def test_create_order_returns_201(api):
    response = api.create_order(new_order_payload())
    assert response.status_code == 201, f"заказ не создан: {response.text}"


def test_create_order_returns_track(api):
    response = api.create_order(new_order_payload())
    assert "track" in response.json(), f"в ответе нет номера трека: {response.text}"


@pytest.mark.xfail(reason="сервер не проверяет срок аренды, apitest-2", strict=True)
def test_create_order_with_rent_time_8_returns_400(api):
    # срок аренды по требованиям от 1 до 7 дней
    response = api.create_order(new_order_payload(rentTime=8))
    assert response.status_code == 400, f"срок аренды 8 дней принят: {response.text}"


@pytest.mark.xfail(reason="сервер принимает дату в прошлом, apitest-2", strict=True)
def test_create_order_with_past_delivery_date_returns_400(api):
    # дату раньше завтрашней выбрать нельзя
    response = api.create_order(new_order_payload(deliveryDate="2026-01-01"))
    assert response.status_code == 400, f"прошедшая дата принята: {response.text}"


@pytest.mark.xfail(reason="сервер принимает телефон с буквами, apitest-2", strict=True)
def test_create_order_with_letters_in_phone_returns_400(api):
    response = api.create_order(new_order_payload(phone="+7916123abcd"))
    assert response.status_code == 400, f"телефон с буквами принят: {response.text}"


@pytest.mark.xfail(reason="сервер принимает несуществующую станцию, apitest-2", strict=True)
def test_create_order_with_unavailable_station_returns_400(api):
    response = api.create_order(new_order_payload(metroStation="120"))
    assert response.status_code == 400, f"несуществующая станция принята: {response.text}"
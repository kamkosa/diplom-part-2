# Камко Светлана, 50-я когорта, проект "Яндекс Самокат"
# выдача заказа по номеру трека: один тест - одна проверка
# заказ создается в фикстуре created_track, это предусловие, а не проверка

from utils.data import new_order_payload


def test_order_by_track_returns_200(api, created_track):
    response = api.get_order_by_track(created_track)
    assert response.status_code == 200, f"заказ по треку {created_track} не вернулся: {response.text}"


def test_order_by_track_returns_same_track(api, created_track):
    order = api.get_order_by_track(created_track).json()["order"]
    assert order["track"] == int(created_track), f"в ответе другой трек: {order['track']}"


def test_order_by_track_returns_same_name(api, created_track):
    order = api.get_order_by_track(created_track).json()["order"]
    assert order["firstName"] == "Анна", f"в ответе другое имя: {order['firstName']}"


def test_order_by_track_returns_same_address(api, created_track):
    order = api.get_order_by_track(created_track).json()["order"]
    assert order["address"] == "ул. Ленина, 5", f"в ответе другой адрес: {order['address']}"


def test_order_by_track_returns_status_new(api, created_track):
    order = api.get_order_by_track(created_track).json()["order"]
    assert order["status"] == 0, f"новый заказ имеет статус не 0: {order['status']}"


def test_unknown_track_returns_404(api):
    response = api.get_order_by_track(999999999)
    assert response.status_code == 404, f"несуществующий трек отвечает не 404: {response.status_code}"


def test_track_without_number_returns_400(api):
    # requests не подставляет параметр со значением None, получаем запрос без t
    response = api.get_order_by_track(None)
    assert response.status_code == 400, f"запрос без номера трека отвечает не 400: {response.status_code}"
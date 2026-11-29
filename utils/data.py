# тестовые данные для заказа


def new_order_payload(**changes):
    # корректный заказ: станция 1, срок аренды 3, дата доставки будущая
    # что не устраивает в конкретной проверке - перезаписываем аргументом,
    # например new_order_payload(rentTime=8) или new_order_payload(phone="+7916123abcd")
    order = {
        "firstName": "Анна",
        "lastName": "Иванова",
        "address": "ул. Ленина, 5",
        "metroStation": "1",
        "phone": "+79161234567",
        "rentTime": 3,
        "deliveryDate": "2026-12-10",
        "comment": "Автотест",
        "color": ["BLACK"],
    }
    order.update(changes)
    return order
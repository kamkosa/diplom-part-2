# тестовые данные для заказа

def new_order_payload():
    # станция 1 валидная, rentTime в диапазоне 1-7
    return {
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
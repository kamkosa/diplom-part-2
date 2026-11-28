import requests


class SelfcatAPI:
    # клиент API стенда, ко всем путям добавляет префикс /api
    # в документации его нет, но сервер без него отдаёт 404

    def __init__(self, base_url, timeout=15):
        self.base = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({"Content-Type": "application/json"})

    def _url(self, path):
        return f"{self.base}/api{path}"

    def create_courier(self, login, password, first_name):
        body = {"login": login, "password": password, "firstName": first_name}
        return self.session.post(self._url("/v1/courier"), json=body, timeout=self.timeout)

    def create_order(self, order):
        return self.session.post(self._url("/v1/orders"), json=order, timeout=self.timeout)

    def get_order_by_track(self, track):
        return self.session.get(self._url("/v1/orders/track"), params={"t": track}, timeout=self.timeout)

    def ping(self):
        return self.session.get(self._url("/v1/ping"), timeout=self.timeout)
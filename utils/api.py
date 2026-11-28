"""Клиент API стенда Яндекс Самокат."""
from __future__ import annotations

import requests


class SelfcatAPI:
    def __init__(self, base_url: str, timeout: int = 15):
        self.base = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({"Content-Type": "application/json"})

    def _url(self, path: str) -> str:
        # в документации пути указаны без префикса /api, сервер его требует
        return f"{self.base}/api{path}"

    def create_courier(self, login: str, password: str, first_name: str) -> requests.Response:
        return self.session.post(
            self._url("/v1/courier"),
            json={"login": login, "password": password, "firstName": first_name},
            timeout=self.timeout,
        )

    def create_order(self, order: dict) -> requests.Response:
        return self.session.post(self._url("/v1/orders"), json=order, timeout=self.timeout)

    def get_order_by_track(self, track) -> requests.Response:
        return self.session.get(
            self._url("/v1/orders/track"), params={"t": track}, timeout=self.timeout
        )

    def ping(self) -> requests.Response:
        return self.session.get(self._url("/v1/ping"), timeout=self.timeout)

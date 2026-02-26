import requests
from dataclasses import dataclass
from typing import Any, Optional

from config.settings import BASE_URL, TIMEOUT


@dataclass
class SafeResponse:
    status_code: int
    json_data: Optional[Any] = None
    error: Optional[str] = None

    def json(self):
        return self.json_data


def get_orders_list() -> requests.Response:
    return requests.get(f"{BASE_URL}/api/v1/orders", timeout=TIMEOUT)


def safe_get_orders_list() -> SafeResponse:

    try:
        r = get_orders_list()
        try:
            data = r.json()
        except Exception:
            data = None
        return SafeResponse(status_code=r.status_code, json_data=data)
    except requests.exceptions.RequestException as e:
        return SafeResponse(status_code=0, error=str(e))
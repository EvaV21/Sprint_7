import requests
from dataclasses import dataclass
from typing import Any, Optional

from config.settings import BASE_URL, TIMEOUT
from helpers.generators import generate_random_string


def register_new_courier_and_return_login_password():
    login_pass = []

    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)

    payload = {
        "login": login,
        "password": password,
        "firstName": first_name
    }

    response = requests.post(f"{BASE_URL}/api/v1/courier", data=payload, timeout=TIMEOUT)

    if response.status_code == 201:
        login_pass.append(login)
        login_pass.append(password)
        login_pass.append(first_name)

    return login_pass


def create_courier(payload: dict) -> requests.Response:
    return requests.post(f"{BASE_URL}/api/v1/courier", data=payload, timeout=TIMEOUT)


def login_courier(payload: dict) -> requests.Response:
    return requests.post(f"{BASE_URL}/api/v1/courier/login", data=payload, timeout=TIMEOUT)


def delete_courier(courier_id: int) -> requests.Response:
    return requests.delete(f"{BASE_URL}/api/v1/courier/{courier_id}", timeout=TIMEOUT)


@dataclass
class SafeResponse:
    status_code: int
    json_data: Optional[Any] = None
    error: Optional[str] = None

    def json(self):
        return self.json_data


def safe_login_courier(payload: dict) -> SafeResponse:
    try:
        r = login_courier(payload)
        try:
            data = r.json()
        except Exception:
            data = None
        return SafeResponse(status_code=r.status_code, json_data=data)
    except requests.exceptions.RequestException as e:
        return SafeResponse(status_code=0, error=str(e))
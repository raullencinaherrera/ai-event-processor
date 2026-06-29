import requests

ENGINE_URL = "http://localhost:8001/inputs"


def send_to_engine(payload: dict) -> dict:
    response = requests.post(ENGINE_URL, json=payload, timeout=10)
    response.raise_for_status()
    return response.json()
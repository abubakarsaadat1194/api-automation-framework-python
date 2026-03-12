import requests
from utils.config import BASE_URL
from utils.logger import get_logger

logger = get_logger()


DEFAULT_HEADERS = {
    "User-Agent": "Mozilla/5.0",
    "Content-Type": "application/json"
}


class APIClient:

    @staticmethod
    def post(endpoint, payload=None, headers=None):

        url = f"{BASE_URL}{endpoint}"

        if headers:
            headers.update(DEFAULT_HEADERS)
        else:
            headers = DEFAULT_HEADERS

        logger.info(f"REQUEST → POST {url}")
        logger.info(f"PAYLOAD → {payload}")

        response = requests.post(
            url,
            json=payload,
            headers=headers,
            timeout=10
        )

        logger.info(f"STATUS → {response.status_code}")
        logger.info(f"RESPONSE → {response.text}")

        return response


    @staticmethod
    def get(endpoint, headers=None):

        url = f"{BASE_URL}{endpoint}"

        if headers:
            headers.update(DEFAULT_HEADERS)
        else:
            headers = DEFAULT_HEADERS

        logger.info(f"REQUEST → GET {url}")

        response = requests.get(
            url,
            headers=headers,
            timeout=10
        )

        logger.info(f"STATUS → {response.status_code}")
        logger.info(f"RESPONSE → {response.text}")

        return response


    @staticmethod
    def put(endpoint, payload=None, headers=None):

        url = f"{BASE_URL}{endpoint}"

        if headers:
            headers.update(DEFAULT_HEADERS)
        else:
            headers = DEFAULT_HEADERS

        response = requests.put(
            url,
            json=payload,
            headers=headers,
            timeout=10
        )

        return response


    @staticmethod
    def delete(endpoint, headers=None):

        url = f"{BASE_URL}{endpoint}"

        if headers:
            headers.update(DEFAULT_HEADERS)
        else:
            headers = DEFAULT_HEADERS

        response = requests.delete(
            url,
            headers=headers,
            timeout=10
        )

        return response
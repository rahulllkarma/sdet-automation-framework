import requests
import logging
from framework.config.config import config

logger = logging.getLogger(__name__)


class APIClient:
    """
    Reusable API client with centralised logging, timeout,
    and error handling. Wraps the requests library.
    """

    def __init__(self, base_url=None):
        self.base_url = base_url or config.BASE_URL
        self.session = requests.Session()
        self.session.headers.update(config.HEADERS)
        self.timeout = config.TIMEOUT

    def get(self, endpoint, params=None, **kwargs):
        url = f"{self.base_url}{endpoint}"
        logger.info(f"GET {url} | params={params}")
        response = self.session.get(url, params=params, timeout=self.timeout, **kwargs)
        logger.info(f"Response: {response.status_code}")
        return response

    def post(self, endpoint, payload=None, **kwargs):
        url = f"{self.base_url}{endpoint}"
        logger.info(f"POST {url} | payload={payload}")
        response = self.session.post(url, json=payload, timeout=self.timeout, **kwargs)
        logger.info(f"Response: {response.status_code}")
        return response

    def put(self, endpoint, payload=None, **kwargs):
        url = f"{self.base_url}{endpoint}"
        logger.info(f"PUT {url} | payload={payload}")
        response = self.session.put(url, json=payload, timeout=self.timeout, **kwargs)
        logger.info(f"Response: {response.status_code}")
        return response

    def delete(self, endpoint, **kwargs):
        url = f"{self.base_url}{endpoint}"
        logger.info(f"DELETE {url}")
        response = self.session.delete(url, timeout=self.timeout, **kwargs)
        logger.info(f"Response: {response.status_code}")
        return response

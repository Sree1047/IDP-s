"""Generic HTTP library: every API call goes through here (logging, timeout, status validation)."""
import os
import time

try:  # use the OS certificate store (corporate proxies); must precede importing requests
    import truststore
    truststore.inject_into_ssl()
except ImportError:
    pass

import requests

from utils.config_reader import Config
from utils.logger import get_logger

log = get_logger("api")


class ApiClient:
    def __init__(self):
        self.base_url = os.environ.get("REQRES_BASE_URL") or Config.get("api", "base_url")
        self.timeout = Config.get_int("waits", "api_timeout")
        self.max_retries = Config.get_int("api", "max_retries")
        self.session = requests.Session()
        self.session.headers["Content-Type"] = "application/json"
        key = os.environ.get("REQRES_API_KEY") or Config.get("api", "api_key")
        if key:
            self.session.headers["x-api-key"] = key

    def request(self, method, path, expected_status, **kwargs):
        """Send a request and validate the status code BEFORE returning the response."""
        url = self.base_url + path
        for attempt in range(self.max_retries + 1):
            try:
                response = self.session.request(method, url, timeout=self.timeout, **kwargs)
            except requests.RequestException as exc:
                log.error("%s %s failed: %s", method, url, exc)
                raise
            if response.status_code != 429 or attempt == self.max_retries:
                break
            if response.headers.get("X-Ratelimit-Remaining") == "0":
                # Daily quota exhausted: retrying cannot help
                log.error("reqres.in daily request quota exhausted. Set REQRES_API_KEY in .env "
                          "(free key from reqres.in) or wait for the reset. Body: %s", response.text[:200])
                break
            # Rate limited: back off for the server-provided time before retrying
            wait_s = min(int(response.headers.get("Retry-After", 5)), 60)
            log.warning("429 rate limited on %s; retry %s/%s in %ss", url, attempt + 1, self.max_retries, wait_s)
            time.sleep(wait_s)
        log.info("%s %s -> %s", method, response.url, response.status_code)
        if response.status_code != expected_status:
            log.error("Unexpected status %s (expected %s). Body: %s",
                      response.status_code, expected_status, response.text[:500])
            raise AssertionError(f"{method} {url}: expected status {expected_status} "
                                 f"but got {response.status_code}")
        return response

    def get(self, path, params=None, expected_status=200):
        return self.request("GET", path, expected_status, params=params)

    def post(self, path, payload, expected_status=201):
        return self.request("POST", path, expected_status, json=payload)

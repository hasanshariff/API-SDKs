import time
from typing import Any, Dict, Optional
import requests
from .errors import map_error, NetworkError

DEFAULT_TIMEOUT = 10.0

class HttpClient:
    def __init__(self, base_url: str, user_agent: str, timeout: float = DEFAULT_TIMEOUT,
                 max_retries: int = 3):
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()
        # Reddit requires a descriptive UA
        self.session.headers.update({"User-Agent": user_agent})
        self.timeout = timeout
        self.max_retries = max_retries

    def request(self, method: str, path: str, **kwargs) -> Dict[str, Any]:
        url = f"{self.base_url}{path}"
        for attempt in range(self.max_retries + 1):
            try:
                resp = self.session.request(method, url, timeout=self.timeout, **kwargs)
            except requests.RequestException as e:
                if attempt < self.max_retries:
                    time.sleep(2 ** attempt)
                    continue
                raise NetworkError(str(e)) from e

            # Handle rate limiting (429) with Retry-After header if present
            if resp.status_code == 429 and attempt < self.max_retries:
                retry_after = resp.headers.get("Retry-After")
                delay = int(retry_after) if retry_after and retry_after.isdigit() else (2 ** attempt)
                time.sleep(delay)
                continue

            if 200 <= resp.status_code < 300:
                # Reddit returns JSON; ensure it parses
                return resp.json()

            # Retry on some transient errors
            if resp.status_code in (500, 502, 503, 504) and attempt < self.max_retries:
                time.sleep(2 ** attempt)
                continue

            # Non-retriable or retries exhausted
            raise map_error(resp.status_code, resp.text)

        raise NetworkError("Exhausted retries without a successful response.")

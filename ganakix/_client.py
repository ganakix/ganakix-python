"""The HTTP call behind every method: the key in the Authorization header,
JSON in and out, and a GanakixError for any reply that is not a success.
No retry, no cache, no dependency: the standard library's urllib, which a
caller may replace with its own transport (a test, a proxy, another library).
"""

import json
import re
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Callable, Dict, Mapping, Optional, Tuple

from ._operations import Operations

DEFAULT_BASE_URL = "https://api.ganakix.com/v1"
VERSION = "0.1.0"

# (method, url, headers, body bytes or None, timeout) -> (status, headers, body bytes)
Transport = Callable[[str, str, Mapping[str, str], Optional[bytes], float], Tuple[int, Mapping[str, str], bytes]]


class GanakixError(Exception):
    """A reply that is not a success: the HTTP status, and the API's error code and message when it sent them."""

    def __init__(self, status: int, body: Any, request_id: Optional[str]):
        err = body.get("error") if isinstance(body, dict) and isinstance(body.get("error"), dict) else {}
        self.status = status
        self.code = err.get("code")
        self.request_id = request_id
        self.body = body
        text = str(status) + (f" {self.code}" if self.code else "") + (f": {err['message']}" if err.get("message") else "")
        super().__init__(text)


def _urllib_transport(method: str, url: str, headers: Mapping[str, str], body: Optional[bytes], timeout: float):
    req = urllib.request.Request(url, data=body, method=method, headers=dict(headers))
    try:
        with urllib.request.urlopen(req, timeout=timeout) as res:
            return res.status, {k.lower(): v for k, v in res.headers.items()}, res.read()
    except urllib.error.HTTPError as e:
        return e.code, {k.lower(): v for k, v in (e.headers or {}).items()}, e.read()


def build_url(base_url: str, path: str, path_params: Optional[Dict[str, str]] = None, query: Optional[Dict[str, Any]] = None) -> str:
    def fill(name: str) -> str:
        value = (path_params or {}).get(name)
        if value is None or value == "":
            raise TypeError(f"missing path parameter {name}")
        return urllib.parse.quote(str(value), safe="")

    filled = path
    for name in [p[1:-1] for p in re.findall(r"\{\w+\}", path)]:
        filled = filled.replace("{" + name + "}", fill(name))
    pairs = [(k, str(v).lower() if isinstance(v, bool) else str(v)) for k, v in (query or {}).items() if v is not None]
    qs = urllib.parse.urlencode(pairs, quote_via=urllib.parse.quote)
    return base_url.rstrip("/") + filled + ("?" + qs if qs else "")


class Client(Operations):
    """The Ganakix API client: one method per route (see _operations.py).

        client = Client(api_key=os.environ["GANAKIX_API_KEY"])
        reply = client.panchanga({"datetime_utc": "...", "latitude": 0, "longitude": 0})
    """

    def __init__(self, api_key: str, *, base_url: str = DEFAULT_BASE_URL, timeout: float = 30.0,
                 transport: Optional[Transport] = None):
        if not api_key:
            raise TypeError("api_key is required")
        self._api_key = api_key
        self._base_url = base_url
        self._timeout = timeout
        self._transport = transport or _urllib_transport

    def __repr__(self) -> str:  # never shows the key
        return f"Client(base_url={self._base_url!r})"

    def _call(self, method, path, *, path_params=None, query=None, body=None, request_id=None):
        headers = {
            "authorization": f"Bearer {self._api_key}",
            "accept": "application/json",
            "user-agent": f"ganakix-python/{VERSION}",
        }
        data = None
        if body is not None:
            headers["content-type"] = "application/json"
            data = json.dumps(body).encode("utf-8")
        if request_id:
            headers["x-request-id"] = request_id
        status, res_headers, raw = self._transport(method, build_url(self._base_url, path, path_params, query),
                                                    headers, data, self._timeout)
        text = raw.decode("utf-8") if raw else ""
        try:
            parsed: Any = json.loads(text) if text else None
        except ValueError:
            parsed = text
        if status < 200 or status > 299:
            raise GanakixError(status, parsed, {k.lower(): v for k, v in res_headers.items()}.get("x-request-id"))
        return parsed

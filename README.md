# ganakix (Python)

A thin client for the Ganakix astrology API: one method per route, standard
library only.

> Preview release, version 0.1.1.

Get a free API key at https://ganakix.com. API reference: https://ganakix.com/docs/reference

## Install

From PyPI ([ganakix](https://pypi.org/project/ganakix/)):

```sh
pip install ganakix
# or: uv add ganakix
```

Or from GitHub:

```sh
pip install git+https://github.com/ganakix/ganakix-python
# or: uv add git+https://github.com/ganakix/ganakix-python
```

## Quickstart

```python
import os
from ganakix import Client, GanakixError

client = Client(os.environ["GANAKIX_API_KEY"])

try:
    reply = client.panchanga({
        "datetime_utc": "2024-06-15T04:00:00Z",
        "latitude": 51.5074,
        "longitude": -0.1278,
        "timezone": "Europe/London",
    })
    print(reply["data"])
except GanakixError as e:
    print(e.status, e.code, e.request_id)
```

POST routes take the request body as a dict; GET routes take their path and
query parameters as arguments. Every method also takes `request_id=`. It
returns the API's reply as sent: `success`, `version`, `request_id`,
`timestamp` and `data`.

- `base_url`: defaults to `https://api.ganakix.com/v1`.
- `timeout`: seconds, default 30.
- `transport`: your own function, for tests or another HTTP library.

Any reply outside 2xx raises `GanakixError` with `status`, `code`,
`request_id` and the parsed `body`.

## Live smoke test

One live `/birth-chart` call with a made-up chart, to check a key and a server. It needs `GANAKIX_API_KEY`; `GANAKIX_BASE_URL` is optional (the default is `https://api.ganakix.com/v1`). It prints the request id and exits 0 on success, 1 on an error reply, 2 without a key. It never prints the key.

```sh
GANAKIX_API_KEY=... python smoke/smoke.py
```

## Develop

```sh
python -m unittest discover -s tests
```

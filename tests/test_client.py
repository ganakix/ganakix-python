"""The client against a mock transport: no network, no key. ``python -m unittest``."""

import json
import unittest

from ganakix import Client, GanakixError

KEY = "test-key-not-real"


def mock(status, reply, seen):
    def transport(method, url, headers, body, timeout):
        seen.append({"method": method, "url": url, "headers": dict(headers), "body": body})
        return status, {"X-Request-Id": "req-1"}, json.dumps(reply).encode("utf-8")
    return transport


class ClientTest(unittest.TestCase):
    def test_posts_json_with_the_key_and_returns_the_envelope(self):
        seen = []
        envelope = {"success": True, "version": "1", "request_id": "r", "timestamp": "t", "data": {"tithi": "made-up"}}
        c = Client(KEY, base_url="https://mock.invalid/v1/", transport=mock(200, envelope, seen))
        self.assertEqual(c.panchanga({"datetime_utc": "2000-01-01T00:00:00Z"}, request_id="abc"), envelope)
        s = seen[0]
        self.assertEqual(s["url"], "https://mock.invalid/v1/panchanga")
        self.assertEqual(s["method"], "POST")
        self.assertEqual(s["headers"]["authorization"], "Bearer " + KEY)
        self.assertEqual(s["headers"]["x-request-id"], "abc")
        self.assertEqual(json.loads(s["body"]), {"datetime_utc": "2000-01-01T00:00:00Z"})

    def test_fills_path_parameters_and_leaves_out_unset_query_values(self):
        seen = []
        c = Client(KEY, base_url="https://mock.invalid/v1", transport=mock(200, {"success": True}, seen))
        c.tarot_cards_card_id("major 00/fool")
        c.location_search("made-up town", limit=3)
        self.assertEqual(seen[0]["url"], "https://mock.invalid/v1/tarot/cards/major%2000%2Ffool")
        self.assertIsNone(seen[0]["body"])
        self.assertEqual(seen[1]["url"], "https://mock.invalid/v1/location/search?q=made-up%20town&limit=3")

    def test_raises_with_the_api_code_and_request_id(self):
        seen = []
        c = Client(KEY, transport=mock(422, {"error": {"code": "INVALID_DATE", "message": "bad date"}}, seen))
        with self.assertRaises(GanakixError) as ctx:
            c.birth_chart({})
        e = ctx.exception
        self.assertEqual((e.status, e.code, e.request_id), (422, "INVALID_DATE", "req-1"))
        self.assertNotIn(KEY, str(e))
        self.assertNotIn(KEY, repr(c))
        self.assertTrue(seen[0]["url"].startswith("https://api.ganakix.com/v1/birth-chart"))

    def test_needs_a_key(self):
        with self.assertRaises(TypeError):
            Client("")


if __name__ == "__main__":
    unittest.main()

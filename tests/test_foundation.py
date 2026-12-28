"""Behavioral checks for the read-only server boundary."""

import json
import threading
import unittest
from http.server import HTTPServer
from urllib.error import HTTPError
from urllib.request import Request, urlopen

from jarvis_friday.config import load_settings
from jarvis_friday.server import Handler


class ConfigurationTests(unittest.TestCase):
    def test_local_defaults(self) -> None:
        self.assertEqual(load_settings({}).host, "127.0.0.1")

    def test_production_and_non_loopback_refused(self) -> None:
        for values in ({"APP_ENV": "production"}, {"APP_HOST": "0.0.0.0"}):
            with self.subTest(values=values), self.assertRaises(ValueError):
                load_settings(values)


class HttpTests(unittest.TestCase):
    def setUp(self) -> None:
        self.server = HTTPServer(("127.0.0.1", 0), Handler)
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.url = f"http://127.0.0.1:{self.server.server_port}"

    def tearDown(self) -> None:
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(timeout=2)

    def test_read_only_status(self) -> None:
        with urlopen(f"{self.url}/api/status", timeout=2) as response:
            self.assertEqual(response.status, 200)
            self.assertEqual(response.headers["Cache-Control"], "no-store")
            self.assertEqual(json.load(response)["phase"], "foundation")
        with self.assertRaises(HTTPError) as error:
            urlopen(
                Request(f"{self.url}/api/status", data=b"{}", method="POST"), timeout=2
            )
        self.assertEqual(error.exception.code, 405)

    def test_unknown_paths_are_not_served(self) -> None:
        with self.assertRaises(HTTPError) as error:
            urlopen(f"{self.url}/../../docs/PRODUCT_CHARTER.md", timeout=2)
        self.assertEqual(error.exception.code, 404)

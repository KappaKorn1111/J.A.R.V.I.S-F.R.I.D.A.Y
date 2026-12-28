"""API contract and fail-closed infrastructure checks."""

import asyncio
import os
import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient
from pydantic import ValidationError

from app.config import DependencyName, Settings
from app.main import create_app


class Probe:
    def __init__(self, name: DependencyName, result: bool = True) -> None:
        self.name = name
        self.result = result

    async def check(self) -> bool:
        return self.result


class BrokenProbe(Probe):
    async def check(self) -> bool:
        raise RuntimeError("postgres://private-user:private-password@localhost")


class SlowProbe(Probe):
    async def check(self) -> bool:
        await asyncio.sleep(0.1)
        return True


class ApiTests(unittest.TestCase):
    def setUp(self) -> None:
        self.client = TestClient(
            create_app(Settings(environment="test")), raise_server_exceptions=False
        )

    def tearDown(self) -> None:
        self.client.close()

    def test_health_typed_and_headers(self) -> None:
        result = self.client.get("/api/v1/health", headers={"X-Request-ID": "test_123"})
        self.assertEqual(result.status_code, 200)
        self.assertEqual(
            result.json(), {"status": "ok", "service": "jarvis-friday", "version": "0.1.0"}
        )
        self.assertEqual(result.headers["x-request-id"], "test_123")
        self.assertEqual(result.headers["x-content-type-options"], "nosniff")
        self.assertEqual(result.headers["cache-control"], "no-store")
        self.assertIn("/api/v1/health", self.client.get("/api/v1/openapi.json").json()["paths"])

    def test_readiness_no_required_dependencies(self) -> None:
        result = self.client.get("/api/v1/readiness")
        self.assertEqual(result.status_code, 200)
        self.assertEqual(result.json(), {"status": "ready", "dependencies": []})

    def test_declared_dependency_without_adapter_fails_closed(self) -> None:
        with TestClient(
            create_app(Settings(environment="test", required_dependencies=("postgres",)))
        ) as client:
            result = client.get("/api/v1/readiness")
        self.assertEqual(result.status_code, 503)
        self.assertEqual(
            result.json(),
            {
                "status": "not_ready",
                "dependencies": [{"name": "postgres", "status": "unavailable"}],
            },
        )

    def test_probe_success_failure_exception_and_timeout(self) -> None:
        settings = Settings(environment="test", required_dependencies=("postgres", "redis"))
        with TestClient(create_app(settings, [Probe("postgres"), Probe("redis", False)])) as client:
            result = client.get("/api/v1/readiness")
        self.assertEqual(result.status_code, 503)
        self.assertEqual(
            result.json()["dependencies"],
            [{"name": "postgres", "status": "ready"}, {"name": "redis", "status": "unavailable"}],
        )

        with TestClient(
            create_app(
                Settings(environment="test", required_dependencies=("postgres",)),
                [BrokenProbe("postgres")],
            )
        ) as client:
            result = client.get("/api/v1/readiness")
        self.assertEqual(result.status_code, 503)
        self.assertNotIn("private-password", result.text)

        short = Settings(
            environment="test", required_dependencies=("redis",), readiness_timeout_seconds=0.01
        )
        with TestClient(create_app(short, [SlowProbe("redis")])) as client:
            result = client.get("/api/v1/readiness")
        self.assertEqual(result.status_code, 503)
        with self.assertRaises(ValueError):
            create_app(short, [Probe("postgres")])

    def test_invalid_requests_share_error_envelope(self) -> None:
        for method, path, status in (
            ("GET", "/api/v1/health?view=invalid", 422),
            ("GET", "/api/v1/missing", 404),
            ("POST", "/api/v1/health", 405),
        ):
            with self.subTest(method=method, path=path):
                result = self.client.request(method, path, headers={"X-Request-ID": "bad id"})
                self.assertEqual(result.status_code, status)
                self.assertEqual(set(result.json()), {"error"})
                error = result.json()["error"]
                self.assertEqual(set(error), {"code", "message", "request_id"})
                self.assertEqual(error["request_id"], result.headers["x-request-id"])
                self.assertNotEqual(error["request_id"], "bad id")

    def test_unexpected_exception_is_sanitized(self) -> None:
        app = create_app(Settings(environment="test"))

        @app.get("/api/v1/test-exception")
        def broken() -> None:
            raise RuntimeError("secret-password")

        with TestClient(app, raise_server_exceptions=False) as client:
            result = client.get("/api/v1/test-exception")
        self.assertEqual(result.status_code, 500)
        self.assertEqual(result.json()["error"]["code"], "internal_error")
        self.assertNotIn("secret-password", result.text)
        self.assertEqual(result.json()["error"]["request_id"], result.headers["x-request-id"])

    def test_cors_exact_origins(self) -> None:
        app = create_app(Settings(environment="test", cors_origins=("https://example.com",)))
        with TestClient(app) as client:
            allowed = client.options(
                "/api/v1/health",
                headers={"Origin": "https://example.com", "Access-Control-Request-Method": "GET"},
            )
            denied = client.options(
                "/api/v1/health",
                headers={"Origin": "https://other.example", "Access-Control-Request-Method": "GET"},
            )
        self.assertEqual(allowed.headers["access-control-allow-origin"], "https://example.com")
        self.assertNotIn("access-control-allow-origin", denied.headers)
        self.assertNotIn("access-control-allow-credentials", allowed.headers)

    def test_environment_settings(self) -> None:
        with patch.dict(
            os.environ, {"APP_ENV": "test", "APP_REQUIRED_DEPENDENCIES": '["postgres"]'}, clear=True
        ):
            settings = Settings()
        self.assertEqual(settings.environment, "test")
        self.assertEqual(settings.required_dependencies, ("postgres",))
        with self.assertRaises(ValidationError):
            Settings(environment="production")
        with self.assertRaises(ValidationError):
            Settings(environment="test", cors_origins=("*",))
        with self.assertRaises(ValidationError):
            Settings(environment="test", host="0.0.0.0")


if __name__ == "__main__":
    unittest.main()

"""Check the shared schema against the backend status payload."""

import json
import re
from pathlib import Path

from jarvis_friday.status import get_status

ROOT = Path(__file__).resolve().parents[1]


def check() -> None:
    schema = json.loads(
        (ROOT / "packages/contracts/status.schema.json").read_text("utf-8")
    )
    payload = get_status()
    if schema["type"] != "object" or schema["additionalProperties"] is not False:
        raise SystemExit("Invalid status schema")
    if set(payload) != set(schema["required"]) or set(payload) != set(
        schema["properties"]
    ):
        raise SystemExit("Status keys differ from contract")
    if payload["service"] != schema["properties"]["service"]["const"]:
        raise SystemExit("Status service differs from contract")
    if payload["phase"] != schema["properties"]["phase"]["const"]:
        raise SystemExit("Status phase differs from contract")
    if not re.fullmatch(schema["properties"]["version"]["pattern"], payload["version"]):
        raise SystemExit("Status version differs from contract")
    print("Status contract matches backend payload")


if __name__ == "__main__":
    check()

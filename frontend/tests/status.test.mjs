import assert from "node:assert/strict";
import test from "node:test";
import { isStatusPayload } from "../dist/packages/contracts/src/status.js";

test("status guard accepts only the agreed read-only contract", () => {
  assert.equal(
    isStatusPayload({
      service: "jarvis-friday",
      phase: "foundation",
      version: "0.1.0",
    }),
    true,
  );
  assert.equal(
    isStatusPayload({
      service: "jarvis-friday",
      phase: "ready",
      version: "0.1.0",
    }),
    false,
  );
  assert.equal(
    isStatusPayload({
      service: "jarvis-friday",
      phase: "foundation",
      version: "0.1.0",
      token: "x",
    }),
    false,
  );
});

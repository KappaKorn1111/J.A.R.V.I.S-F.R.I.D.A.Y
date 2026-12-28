import { isStatusPayload } from "../../packages/contracts/src/status.js";

const statusElement = document.querySelector<HTMLElement>("#status");
if (statusElement === null) throw new Error("Status element is missing");

async function showStatus(element: HTMLElement): Promise<void> {
  try {
    const response = await fetch("/api/status", { cache: "no-store" });
    if (!response.ok)
      throw new Error(`Status request failed: ${response.status}`);
    const body: unknown = await response.json();
    if (!isStatusPayload(body))
      throw new Error("Status response does not match contract");
    element.textContent = `Local service online · foundation ${body.version}`;
  } catch {
    element.textContent = "Local service unavailable. No actions were taken.";
  }
}

void showStatus(statusElement);

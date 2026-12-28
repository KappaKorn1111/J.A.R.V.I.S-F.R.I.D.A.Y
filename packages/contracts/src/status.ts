export interface StatusPayload {
  service: "jarvis-friday";
  phase: "foundation";
  version: string;
}

export function isStatusPayload(value: unknown): value is StatusPayload {
  if (typeof value !== "object" || value === null || Array.isArray(value))
    return false;
  const entry = value as Record<string, unknown>;
  return (
    Object.keys(entry).length === 3 &&
    entry.service === "jarvis-friday" &&
    entry.phase === "foundation" &&
    typeof entry.version === "string" &&
    /^\d+\.\d+\.\d+$/.test(entry.version)
  );
}

import { copyFile, mkdir } from "node:fs/promises";
import { fileURLToPath } from "node:url";

const root = fileURLToPath(new URL("../", import.meta.url));
const output = fileURLToPath(new URL("../dist/", import.meta.url));
await mkdir(output, { recursive: true });
await copyFile(`${root}index.html`, `${output}index.html`);

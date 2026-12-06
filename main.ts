// Copy the pre-rendered 6 December 2026 world-news image to /output.
// draw.py (Pillow, DejaVu/Liberation) renders entry.png at 1024x1024 and
// under 1 MiB; this program only checks the PNG header and size, then
// copies it, so two runs write identical bytes.
import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const source = join(here, "entry.png");
const bytes = readFileSync(source);
const SIG = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
if (bytes.length < 8 || !SIG.every((b, i) => bytes[i] === b)) {
  throw new Error("entry.png is not a PNG");
}
if (bytes.length >= 1024 * 1024) {
  throw new Error("entry.png is 1 MiB or larger");
}
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (width !== 1024 || height !== 1024) {
  throw new Error(`entry.png is ${width}x${height}, expected 1024x1024`);
}
mkdirSync(outDir, { recursive: true });
copyFileSync(source, join(outDir, "entry.png"));
console.log(`wrote entry.png (${bytes.length} bytes)`);

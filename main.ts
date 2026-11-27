// news-image-20261127 — "The World in One Day", Friday 27 November 2026.
// SPDX-License-Identifier: MIT
//
// The entry is a single finished image, entry.png, drawn by
// generate_image.py. This program only hands that image to the place
// the grader reads it from. It never runs the generator at grade
// time: the grading sandbox is a pinned node image with no python,
// so rendering there would fail. Running it twice writes identical
// bytes because the input file never changes.
//
// Local check:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { createHash } from "node:crypto";
import {
  existsSync,
  mkdirSync,
  readFileSync,
  statSync,
  writeFileSync,
} from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? join(here, "out");
const target = join(outDir, "entry.png");

if (!existsSync(source)) {
  throw new Error(`committed entry.png not found next to main.ts: ${source}`);
}

const bytes = readFileSync(source);
if (bytes.length > 1048576) {
  throw new Error(`entry.png is ${bytes.length} bytes, over the 1 MiB gate`);
}

// Verify the output is really a 1024x1024 PNG before reporting success:
// PNG signature is 8 bytes, then the IHDR chunk holds width/height
// as big-endian uint32 at offsets 16 and 20.
const isPng = bytes.subarray(0, 8).equals(
  Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]),
);
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (!isPng || width !== 1024 || height !== 1024) {
  throw new Error(`bad entry.png: png=${isPng} ${width}x${height}, want 1024x1024`);
}

mkdirSync(outDir, { recursive: true });
writeFileSync(target, bytes);
const sha256 = createHash("sha256").update(bytes).digest("hex");

// Prove the copy landed byte-identical: re-read the target and compare.
const copied = readFileSync(target);
const copiedSha = createHash("sha256").update(copied).digest("hex");
if (copiedSha !== sha256) {
  throw new Error(`copy mismatch: source ${sha256}, target ${copiedSha}`);
}
console.log(`wrote ${target} (${bytes.length} bytes, ${width}x${height}, sha256 ${sha256})`);

// The Sunday Globe — news-image-20261129 entry (Node 22, standard library only).
//
// The entry image is rendered in advance (see render.py) and shipped beside
// this file as entry.png. This program only copies it to the output directory
// the grader provides, so both grader runs write byte-identical output.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync } from "node:fs";
import { closeSync, fstatSync, openSync, readSync } from "node:fs";
import { join } from "node:path";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const src = new URL("./entry.png", import.meta.url);
const dst = join(outDir, "entry.png");

copyFileSync(src, dst);

// Confirm the copy landed intact: same byte count as the shipped image.
function fileSize(path: string): number {
  const fd = openSync(path, "r");
  try {
    return fstatSync(fd).size;
  } finally {
    closeSync(fd);
  }
}
const copied = fileSize(dst);
const shipped = fileSize(src.pathname);
if (copied !== shipped) {
  throw new Error(`main.ts: copied ${copied} bytes but entry.png ships ${shipped}`);
}
console.log(`main.ts: wrote ${dst} (${copied.toLocaleString("en-US")} bytes)`);

// The gate's limits (from the kit): at most 1 MiB, at most 1024x1024 pixels.
// This only reports on stderr; the copy above happens either way.
for (const line of pictureRefusals(src, { maxBytes: 1048576, maxWidth: 1024, maxHeight: 1024 })) {
  console.error(line);
}

function pictureRefusals(
  file: URL,
  limits: { maxBytes: number; maxWidth: number; maxHeight: number },
): string[] {
  const fd = openSync(file, "r");
  let bytes: number;
  let head: Buffer;
  try {
    bytes = fstatSync(fd).size;
    head = Buffer.alloc(Math.min(bytes, 4 * 1024 * 1024));
    head = head.subarray(0, readSync(fd, head, 0, head.length, 0));
  } finally {
    closeSync(fd);
  }
  const name = file.pathname.slice(file.pathname.lastIndexOf("/") + 1);
  const size = pictureSize(head);
  const found: string[] = [];
  if (bytes > limits.maxBytes) {
    found.push(`picture cap: ${name} is ${bytes.toLocaleString("en-US")} bytes (max ${limits.maxBytes.toLocaleString("en-US")})`);
  }
  if (size === null) {
    found.push(`picture: ${name} is neither a PNG nor a JPEG whose size can be read`);
  } else if (size.width > limits.maxWidth || size.height > limits.maxHeight) {
    found.push(`picture cap: ${name} is ${size.width}x${size.height} pixels (max ${limits.maxWidth}x${limits.maxHeight})`);
  }
  if (found.length === 0) return [];
  const facts = size === null ? `${bytes.toLocaleString("en-US")} bytes` : `${bytes.toLocaleString("en-US")} bytes, ${size.width}x${size.height} pixels`;
  return [
    `main.ts: copied ${name} (${facts}), but the gate refuses it (${found.length} reason${found.length === 1 ? "" : "s"}):`,
    ...found.map((line) => `  ${line}`),
  ];
}

/** A PNG's or JPEG's width and height from its first bytes, or null. */
function pictureSize(b: Uint8Array): { width: number; height: number } | null {
  const u16 = (at: number): number => (b[at]! << 8) | b[at + 1]!;
  const u32 = (at: number): number =>
    (((b[at]! << 24) | (b[at + 1]! << 16) | (b[at + 2]! << 8) | b[at + 3]!) >>> 0);
  const png = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (b.length >= 24 && png.every((v, i) => b[i] === v) && String.fromCharCode(...b.subarray(12, 16)) === "IHDR") {
    return { width: u32(16), height: u32(20) };
  }
  if (b.length < 3 || b[0] !== 0xff || b[1] !== 0xd8 || b[2] !== 0xff) return null;
  let at = 2;
  while (at + 9 <= b.length && b[at] === 0xff) {
    const m = b[at + 1]!;
    if (m === 0xff) at += 1;
    else if (m === 0x01 || (m >= 0xd0 && m <= 0xd8)) at += 2;
    else if (m >= 0xc0 && m <= 0xcf && m !== 0xc4 && m !== 0xc8 && m !== 0xcc) {
      return { width: u16(at + 7), height: u16(at + 5) };
    } else if (m === 0xd9 || m === 0xda) return null;
    else at += 2 + u16(at + 2);
  }
  return null;
}

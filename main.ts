// "THE WORLD TODAY" — Thursday 3 December 2026.
// Node 22, standard library only. The entry image is entry.png beside this
// file (drawn in this session by draw.py); the program copies it to
// /output/entry.png, byte for byte, every run.
//
// Local run:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const SRC = new URL('./entry.png', import.meta.url);
const DEST = join(OUT_DIR, 'entry.png');

// A plain copy is deterministic by construction: no timestamps, no
// randomness, no network — the same source bytes land in /output on
// every run, which is what the two-run gate requires.
copyFileSync(SRC, DEST);

// The grader runs this program twice and demands identical bytes, so
// verify the copy here instead of failing silently on the server.
const srcBytes = readFileSync(SRC);
const outBytes = readFileSync(DEST);
if (!srcBytes.equals(outBytes)) {
  console.error('main.ts: copied entry.png differs from the source');
  process.exit(1);
}

// Local mirror of the gate's picture limits (PNG only, which is what we
// ship): warn on stderr when the image would be refused, but copy it
// either way — the gate decides.
const size = pngSize(srcBytes);
const bytes = statSync(SRC).size;
if (bytes > 1048576) {
  console.error(`main.ts: entry.png is ${bytes} bytes (gate max 1048576)`);
}
if (size === null) {
  console.error('main.ts: entry.png is not a PNG with a readable IHDR');
} else if (size.width > 1024 || size.height > 1024) {
  console.error(`main.ts: entry.png is ${size.width}x${size.height} (gate max 1024x1024)`);
} else {
  console.log(`main.ts: wrote ${DEST} (${bytes} bytes, ${size.width}x${size.height})`);
}

/** Width and height from a PNG IHDR chunk, else null. */
function pngSize(b: Uint8Array): { width: number; height: number } | null {
  const sig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (b.length < 24 || !sig.every((v, i) => b[i] === v)) return null;
  if (String.fromCharCode(...b.subarray(12, 16)) !== 'IHDR') return null;
  const u32 = (at: number): number =>
    ((b[at]! << 24) | (b[at + 1]! << 16) | (b[at + 2]! << 8) | b[at + 3]!) >>> 0;
  return { width: u32(16), height: u32(20) };
}

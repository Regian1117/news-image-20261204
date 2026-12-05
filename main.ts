// Friday 4 December 2026 front page (make.fun news-image-20261204). Node 22, standard library only, no network.
//
// The picture is built ahead of time by build/render.py (HTML + inline SVG rendered with Playwright Chromium) and
// committed as entry.png. This program copies those exact bytes to ${MAKEFUN_OUTPUT_DIR ?? '/output'}/entry.png,
// checks them against the gate's limits and prints their sha256, so two runs always write identical bytes.
//
//   MAKEFUN_OUTPUT_DIR=out node main.ts

import { createHash } from 'node:crypto';
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';

const MAX_BYTES = 1_048_576; // 1 MiB
const MAX_SIDE = 1024;
const PNG_SIG = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];

function checkPng(bytes: Buffer): string[] {
  const problems: string[] = [];
  if (bytes.length > MAX_BYTES) problems.push(`entry.png is ${bytes.length} bytes (max ${MAX_BYTES})`);
  if (bytes.length < 24 || !PNG_SIG.every((v, i) => bytes[i] === v)) {
    problems.push('entry.png does not start with the PNG signature');
  } else if (bytes.toString('latin1', 12, 16) !== 'IHDR') {
    problems.push('entry.png has no IHDR chunk first');
  } else {
    const width = bytes.readUInt32BE(16);
    const height = bytes.readUInt32BE(20);
    if (width < 1 || height < 1 || width > MAX_SIDE || height > MAX_SIDE) {
      problems.push(`entry.png is ${width}x${height} pixels (max ${MAX_SIDE}x${MAX_SIDE})`);
    }
  }
  if (bytes.toString('latin1', bytes.length - 8, bytes.length - 4) !== 'IEND') {
    problems.push('entry.png does not end with an IEND chunk');
  }
  return problems;
}

const bytes = readFileSync(new URL('./entry.png', import.meta.url));
const problems = checkPng(bytes);

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });
writeFileSync(join(outDir, 'entry.png'), bytes);

const sha = createHash('sha256').update(bytes).digest('hex');
console.log(`entry.png ${bytes.length} bytes sha256 ${sha} -> ${join(outDir, 'entry.png')}`);
for (const p of problems) console.error(`main.ts: ${p}`);
if (problems.length) process.exitCode = 1;

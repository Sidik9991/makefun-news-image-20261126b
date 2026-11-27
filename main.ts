// main.ts — entrypoint for makefun-news-image-20261126b.
// Validates the shipped entry.png and copies it byte-for-byte to the
// output directory. Node 22, standard library only; no network, no drawing.
import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { createHash } from "node:crypto";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR;
if (!outDir) {
  throw new Error("MAKEFUN_OUTPUT_DIR is not set");
}

const buf = readFileSync(src);
if (buf.length > 1048576) {
  throw new Error(`entry.png is ${buf.length} bytes, over the 1 MiB limit`);
}
const pngMagic = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (!buf.subarray(0, 8).equals(pngMagic)) {
  throw new Error("entry.png is not a PNG (bad signature)");
}
const width = buf.readUInt32BE(16);
const height = buf.readUInt32BE(20);
if (width > 1024 || height > 1024) {
  throw new Error(`entry.png is ${width}x${height}, over the 1024x1024 limit`);
}
if (!buf.subarray(buf.length - 12).equals(
  Buffer.concat([Buffer.from([0, 0, 0, 0]), Buffer.from("IEND"),
                 Buffer.from([0xae, 0x42, 0x60, 0x82])]))) {
  throw new Error("entry.png has no valid IEND tail");
}

mkdirSync(outDir, { recursive: true });
const dest = join(outDir, "entry.png");
copyFileSync(src, dest);
const written = readFileSync(dest);
const sha = (b: Buffer) => createHash("sha256").update(b).digest("hex");
if (sha(written) !== sha(buf)) {
  throw new Error("copied entry.png differs from the shipped file");
}
console.log(`entry.png ${width}x${height}, ${buf.length} bytes, sha256 ${sha(buf)}`);
console.log(`copied byte-for-byte to ${dest}`);

// The World in One Image — news-image-20261128 entry.
//
// The picture of Saturday 28 November 2026's world news sits beside this file
// as entry.png (drawn by build_image.py). This program's whole job is to copy
// it to the output folder, unchanged, so both grader runs write the same
// bytes. It uses only the Node standard library and no network.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, statSync } from "node:fs";
import { join } from "node:path";

const source = new URL("./entry.png", import.meta.url);
const targetDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";

copyFileSync(source, join(targetDir, "entry.png"));

// A plain-language note if the picture ever breaks the gate's limits
// (1 MiB, 1024 by 1024): the copy still happens, but the run is not quiet.
const bytes = statSync(source).size;
if (bytes > 1048576) {
  console.error(`entry.png is ${bytes} bytes, past the 1048576-byte gate limit`);
}

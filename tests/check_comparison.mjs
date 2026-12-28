// Exercise the pure formatting helper without a JSX compiler or React runtime.
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
const source = readFileSync(new URL("../examples/Comparison.jsx", import.meta.url), "utf8");
const helper = source.slice(source.indexOf("export function formatDifference"), source.indexOf("// React +"));
const { formatDifference } = await import("data:text/javascript," + encodeURIComponent(helper));
assert.equal(formatDifference(10.01, 10.04), "0.1%p 미만 낮음");
assert.equal(formatDifference(10.04, 10.01), "0.1%p 미만 높음");
assert.equal(formatDifference(0, -0), "0.0%p (동률)");
assert.equal(formatDifference(-4, 1), "-5.0%p");
assert.equal(formatDifference(null, 0), "비교 자료 부족");

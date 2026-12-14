"use strict";
// Standalone example of a local regression test, not an external security test.
const assert = require("node:assert/strict");
function normalize(value) {
  return typeof value === "string" ? value.trim() : "";
}
assert.equal(normalize(" hello "), "hello");
assert.equal(normalize(null), "");
assert.equal(normalize(0), "");
console.log("PASS: local JavaScript example");

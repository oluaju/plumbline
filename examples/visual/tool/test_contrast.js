const assert = require("node:assert");
const { parseColour, contrastRatio } = require("./contrast-check.js");

function rounded(fg, bg) {
  const value = contrastRatio(parseColour(fg), parseColour(bg));
  return (Math.round(value * 100) / 100).toFixed(2);
}

assert.equal(rounded("#1C1612", "#F3EFE6"), "15.60");
assert.equal(rounded("#F3EFE6", "#8C2F14"), "7.23");
assert.equal(rounded("#5C534A", "#F3EFE6"), "6.56");
assert.equal(parseColour("nope"), null);

const low = contrastRatio(parseColour("#F3EFE6"), parseColour("#E7E1D6"));
assert.ok(low < 4.5, "paper on raised is below 4.5:1");

console.log("#1C1612 on #F3EFE6: 15.60:1");
console.log("#F3EFE6 on #8C2F14: 7.23:1");
console.log("#5C534A on #F3EFE6: 6.56:1");

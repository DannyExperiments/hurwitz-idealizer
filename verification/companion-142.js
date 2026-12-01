"use strict";
const assert = require("node:assert/strict");

function binomialRow(n) {
  const row = [1n];
  for (let k = 1; k <= n; k++) {
    row.push(row[k - 1] * BigInt(n - k + 1) / BigInt(k));
  }
  return row;
}

function evenSubstitution(polynomial) {
  return polynomial.flatMap((coefficient, index) =>
    index === 0 ? [coefficient] : [0n, coefficient]);
}

function hadamard(left, right) {
  return left.slice(0, right.length).map((coefficient, index) => coefficient * right[index]);
}

let evenTests = 0;
let oddDegreeFailures = 0;
for (let ell = 1; ell <= 64; ell++) {
  const multiplier = evenSubstitution(Array(ell + 1).fill(1n));
  for (let nu = 1; nu <= ell; nu++) {
    const basic = evenSubstitution(binomialRow(nu));
    assert.deepEqual(hadamard(basic, multiplier), basic);
    evenTests++;
  }
  for (let degree = 1; degree < 2 * ell; degree += 2) {
    const stableInput = binomialRow(degree);
    const output = hadamard(stableInput, multiplier);
    assert.equal(output[0], 1n);
    assert.equal(output[degree], 0n);
    assert(output[degree - 1] > 0n);
    oddDegreeFailures++;
  }
}
console.log(JSON.stringify({evenTests, oddDegreeFailures}));

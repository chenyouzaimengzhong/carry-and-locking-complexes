import assert from 'node:assert/strict';

function diagonalRows(m, count, lowSize) {
  const top = 2 ** (m - 1);
  const rows = [];
  for (let direction = 0; direction < 3; direction++) {
    for (let a = 0; a < count; a++) {
      // Reserve each complementary pair for a single direction.
      const pair = direction * Math.ceil(count / 2) + Math.floor(a / 2) + 1;
      const code = a % 2 === 0 ? pair : top / lowSize - 1 - pair;
      const x = top + a;
      const y = code * lowSize + lowSize - 1 - a;
      const z = 2 * top - 1 - x - y;
      const row = [x, y, z];
      rows.push(row.slice(3 - direction).concat(row.slice(0, 3 - direction)));
    }
  }
  return rows;
}

let cases = 0;
let previousCases = 0;
for (let m = 3; m <= 11; m++) {
  const top = 2 ** (m - 1);
  for (let r = 0; r < top; r++) {
    const count = r + 1;
    const s = Math.ceil(Math.log2(count));
    const pairs = 2 ** (m - 2 - s) - 1;
    if (pairs < 3 * Math.ceil(count / 2)) continue;
    if (pairs >= 3 * count) previousCases++;
    const rows = diagonalRows(m, count, 2 ** s);
    assert.equal(rows.length, 3 * count);
    for (const row of rows) {
      assert(row.every(value => value >= 1 && value <= top + r));
    }
    for (const [i, [x]] of rows.entries()) {
      for (const [j, [, y]] of rows.entries()) {
        for (const [k, [, , z]] of rows.entries()) {
          const covers = (x | y | z) === 2 * top - 1;
          const disjoint = ((x & y) | (y & z) | (z & x)) === 0;
          assert.equal(covers && disjoint, i === j && j === k, JSON.stringify({m,r,i,j,k}));
        }
      }
    }
    cases++;
  }
}
assert.equal(previousCases, 33);
console.log(cases, 'cases passed, including', previousCases, 'original cases');

// Two copies with the top bit fixed on different axes.
for (let m = 3; m <= 8; m++) {
  const top = 2 ** (m - 1);
  const complement = i => top - 1 - i;
  const partition = (x, y, z) =>
    (x | y | z) === 2 * top - 1 && ((x & y) | (x & z) | (y & z)) === 0;
  for (let i = 1; i <= top - 2; i++) {
    for (let j = 1; j <= top - 2; j++) {
      for (let k = 1; k <= top - 2; k++) {
        const hit = partition(top, j, complement(k)) && partition(i, top, complement(k));
        assert.equal(hit, i === j && j === k);
      }
    }
  }
}
console.log('Tensor square checked for m = 3 through 8');

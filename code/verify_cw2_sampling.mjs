import assert from 'node:assert/strict';

function tuples(values, length) {
  let result = [[]];
  for (let i = 0; i < length; i++) {
    result = result.flatMap(prefix => values.map(value => [...prefix, value]));
  }
  return result;
}

const colors = [0, 1, 2];
const labels = tuples(colors, 3).filter(row => new Set(row).size === 3);
const edges = [[0, 0], [0, 1], [0, 2], [1, 0]];

// Enumerate colorings of the five vertices from all four observed edge colors.
const fibers = new Map();
for (const assignment of tuples(colors, 5)) {
  if (edges.some(([i, j]) => assignment[i] === assignment[2+j])) continue;
  const key = edges.map(([i, j]) => 3 - assignment[i] - assignment[2+j]).join('');
  fibers.set(key, (fibers.get(key) ?? 0) + 1);
}
for (const [key, count] of fibers) {
  assert.equal(count, new Set(key).size === 1 ? 2 : 1);
}
assert.equal(fibers.size, 45);

// Each nonconstant binary function on three symbols changes in 10 of 12 probes.
for (const f of tuples([0, 1], 3)) {
  if (new Set(f).size === 1) continue;
  let changes = 0;
  for (const order of labels) {
    for (const size of [2, 3]) {
      const values = order.slice(0, size).map(index => f[index]);
      if (new Set(values).size > 1) changes++;
    }
  }
  assert.equal(changes, 10);
}

// Rebuild the two completion tables for the four-copy example.
const tables = [0, 1].map(k => {
  const code = [[1, 1-k], [1, 2], [2, 2]];
  return code.map(([u, v]) => code.map(([w, z]) => {
    const left = k ? [0, w, z, 1] : [w, 0, z, 0];
    const right = k ? [u, 0, 1, v] : [0, u, 0, v];
    return left.map((color, pos) => {
      assert.notEqual(color, right[pos]);
      return 3 - color - right[pos];
    });
  }));
});
const support = new Set(tables.flat(2).map(word => word.join('')));
assert.equal(support.size, 17);
let probes = 0;
let varied = 0;
for (const table of tables) {
  for (const rows of labels) for (const cols of labels) {
    for (const transpose of [false, true]) {
      const words = edges.map(([a, b]) =>
        transpose ? table[rows[b]][cols[a]] : table[rows[a]][cols[b]]);
      for (let pos = 0; pos < 4; pos++) {
        if (new Set(words.map(word => word[pos])).size > 1) varied++;
      }
      probes++;
    }
  }
}
assert.equal(3 * varied, 10 * probes);
console.log({colorPatterns: fibers.size, support: support.size, probes, varied});

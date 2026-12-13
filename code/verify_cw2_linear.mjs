import assert from 'node:assert/strict';

// A row is a sum of the listed input words, each with coefficient one.
function smallRestriction() {
  const x = [], y = [], z = [];
  for (const k of [0, 1]) {
    for (const [u, v] of [[1, 1-k], [1, 2], [2, 2]]) {
      y.push([k === 0 ? [u, 0, v, 0] : [0, u, v, 1]]);
      z.push([k === 0 ? [0, u, 0, v] : [u, 0, 1, v]]);
    }
  }
  for (let i = 0; i < 3; i++) {
    for (let j = 0; j < 3; j++) {
      const row = new Map();
      for (const k of [0, 1]) {
        const left = y[3*k + j][0];
        const right = z[3*k + i][0];
        const word = left.map((color, position) => {
          assert.notEqual(color, right[position]);
          return 3 - color - right[position];
        });
        row.set(word.join(''), word);
      }
      x.push([...row.values()]);
    }
  }
  return {x, y, z};
}

const {x, y, z} = smallRestriction();
for (const axis of [x, y, z]) {
  const inputs = axis.flat().map(word => word.join(''));
  assert.equal(new Set(inputs).size, inputs.length);
}
assert.equal(x.flat().length, 17);
assert.equal(Math.max(...x.map(row => row.length)), 2);

let checked = 0;
let nonzero = 0;
for (const [a, row] of x.entries()) {
  for (const [b, [left]] of y.entries()) {
    for (const [c, [right]] of z.entries()) {
      const value = row.filter(word => word.every((v, p) =>
        v !== left[p] && v !== right[p] && left[p] !== right[p])).length;
      const matches = Math.floor(a / 3) === c % 3 && a % 3 === b % 3
        && Math.floor(b / 3) === Math.floor(c / 3);
      assert.equal(value, Number(matches), JSON.stringify({a,b,c}));
      checked++;
      nonzero += value;
    }
  }
}
assert.equal(checked, 324);
assert.equal(nonzero, 18);
console.log({checked, nonzero});

// Enumerate one-position grids independently by fixing the entire X table.
// For each k, the color of y(0,k) determines every z(k,i) and then every y(j,k).
function gridCount(t) {
  let total = 0;
  for (let code = 0; code < 3 ** (t*t); code++) {
    const table = Array.from({length: t*t}, (_, p) => Math.floor(code / 3**p) % 3);
    let options = 0;
    for (const first of [0, 1, 2]) {
      const zs = Array.from({length:t}, (_, i) => 3 - table[t*i] - first);
      if (zs.some((v,i) => table[t*i] === first)) continue;
      const ys = table.slice(0,t).map(v => 3 - v - zs[0]);
      if (ys.some((v,j) => table[j] === zs[0])) continue;
      if (table.every((v,p) => {
        const w = zs[Math.floor(p / t)];
        return v !== w && 3 - v - w === ys[p % t];
      })) options++;
    }
    total += options ** t;
  }
  return total;
}
for (const t of [1,2,3]) {
  const count = gridCount(t);
  assert.equal(count, 9 * 2**t - 12);
  console.log({t, count});
}

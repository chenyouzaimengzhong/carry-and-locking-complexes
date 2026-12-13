import assert from 'node:assert/strict';

const colors = [0, 1, 2];
const permutations = [[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
const words = colors.flatMap(a => colors.flatMap(b => colors.map(c => [a,b,c])));
const blocks = [];
for (const fixed of permutations) {
  for (const marks of words) {
    const axes = fixed.map(position => words.filter(word =>
      word.every((color, index) => (index === position) === (color === marks[index]))));
    assert(axes.every(axis => axis.length === 4));
    blocks.push({fixed, marks, axes});
  }
}
function hits(a, b, c) {
  let count = 0;
  for (const x of a.axes[0]) for (const y of b.axes[1]) for (const z of c.axes[2]) {
    if (x.every((v,i) => v !== y[i] && v !== z[i] && y[i] !== z[i])) count++;
  }
  return count;
}
function compatible(family) {
  for (const axis of colors) {
    if (new Set(family.flatMap(b => b.axes[axis])).size !== 4 * family.length) return false;
  }
  for (const a of family) for (const b of family) for (const c of family) {
    if (hits(a,b,c) !== (a === b && b === c ? 8 : 0)) return false;
  }
  return true;
}
// Permuting positions and relabeling the three colors at each position normalizes one block.
const counts = [0];
let best = [];
function extend(family, start) {
  counts[family.length] = (counts[family.length] ?? 0) + 1;
  if (family.length > best.length) best = family;
  for (let i = start; i < blocks.length; i++) {
    const trial = [...family, blocks[i]];
    if (compatible(trial)) extend(trial, i + 1);
  }
}
extend([blocks[0]], 1);
console.log({blocks: blocks.length, counts, best: best.map(b => blocks.indexOf(b))});

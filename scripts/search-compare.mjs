// Quick check for a search-index rebuild (Dec 13 2026): compares two semantic indexes built from the SAME pages,
// e.g. one with @huggingface/transformers 3 and one with 4. The browser embeds queries with its own copy of the
// library, so the page vectors must stay the same for search results to stay the same.
// Usage: node scripts/search-compare.mjs <oldDir> <newDir>   (each dir holds search/semantic-index.json + semantic-vectors.bin)
// Prints per-chunk cosine similarity and, for a few test questions, the top-5 pages in each index. Exit 1 if they differ.
import fs from 'node:fs';
import path from 'node:path';

const [A, B] = process.argv.slice(2).map(d => path.resolve(d));
const load = d => ({
  meta: JSON.parse(fs.readFileSync(path.join(d, 'search', 'semantic-index.json'), 'utf8')),
  vec: new Int8Array(fs.readFileSync(path.join(d, 'search', 'semantic-vectors.bin')).buffer.slice(0)),
});
const a = load(A), b = load(B);
const DIM = a.meta.dim;
if (a.meta.chunkPage.length !== b.meta.chunkPage.length) { console.log('chunk counts differ', a.meta.chunkPage.length, b.meta.chunkPage.length); process.exit(1); }
const n = a.meta.chunkPage.length;
const cos = (x, i, y, j) => {
  let d = 0, nx = 0, ny = 0;
  for (let k = 0; k < DIM; k++) { const p = x[i * DIM + k], q = y[j * DIM + k]; d += p * q; nx += p * p; ny += q * q; }
  return d / Math.sqrt(nx * ny || 1);
};
const sims = [];
for (let i = 0; i < n; i++) sims.push(cos(a.vec, i, b.vec, i));
sims.sort((x, y) => x - y);
const mean = sims.reduce((s, x) => s + x, 0) / n;
console.log(`chunks: ${n}  cosine old vs new: mean ${mean.toFixed(4)}  min ${sims[0].toFixed(4)}  p1 ${sims[Math.floor(n * 0.01)].toFixed(4)}`);

const { pipeline } = await import('@huggingface/transformers');
const embed = await pipeline('feature-extraction', a.meta.model, { dtype: a.meta.dtype });
const QUESTIONS = ['how do satellites measure ocean color', 'coral reef restoration', 'free calculus course',
  'how can I help clean up a river', 'teacher lesson plans about forests', 'what is orbital velocity'];
let same = 0;
for (const q of QUESTIONS) {
  const out = await embed([a.meta.queryPrefix + q], { pooling: a.meta.pooling, normalize: true });
  const qv = Int8Array.from(Array.from(out.data, v => Math.max(-127, Math.min(127, Math.round(v * a.meta.scale)))));
  const top = (ix) => {
    const best = new Map();
    for (let i = 0; i < n; i++) { const p = ix.meta.chunkPage[i], s = cos(qv, 0, ix.vec, i); if (!best.has(p) || best.get(p) < s) best.set(p, s); }
    return [...best].sort((x, y) => y[1] - x[1]).slice(0, 5).map(([p]) => ix.meta.pages[p].url || ix.meta.pages[p].u || JSON.stringify(ix.meta.pages[p]).slice(0, 60));
  };
  const ta = top(a), tb = top(b), overlap = ta.filter(x => tb.includes(x)).length;
  if (ta[0] === tb[0]) same++;
  console.log(`\n"${q}"  top-5 overlap ${overlap}/5, same first result: ${ta[0] === tb[0]}\n  old: ${ta.join(', ')}\n  new: ${tb.join(', ')}`);
}
console.log(`\nsame first result for ${same}/${QUESTIONS.length} questions`);
if (mean < 0.98 || same < QUESTIONS.length - 1) { console.log('FAIL: the new index differs from the old one'); process.exit(1); }
console.log('OK: the new index matches the old one');

// Two Sets (Disjoint) — implementasi JavaScript

export function two_sets(...args) {
  const [arr] = args; const seen = new Set();
  for (const x of arr) seen.has(x) ? seen.delete(x) : seen.add(x);
  return [...seen].sort((a,b)=>a-b);
}

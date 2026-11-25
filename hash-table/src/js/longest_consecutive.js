// Longest Consecutive Sequence — implementasi JavaScript

export function longest_consecutive(...args) {
  const set = new Set(args[0]); let best = 0;
  for (const x of set) if (!set.has(x-1)) {
    let y = x; while (set.has(y)) y++; best = Math.max(best, y-x);
  }
  return best;
}

// Longest Substring Without Repeating — implementasi JavaScript

export function longest_unique(...args) {
  const [s] = args;
  const last = new Map(); let start = 0, best = 0;
  for (let i = 0; i < s.length; i++) {
    if (last.has(s[i])) start = Math.max(start, last.get(s[i]) + 1);
    last.set(s[i], i); best = Math.max(best, i - start + 1);
  }
  return best;
}

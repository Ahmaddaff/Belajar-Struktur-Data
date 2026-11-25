// Group Anagrams — implementasi JavaScript

export function group_anagrams(...args) {
  const [arr] = args; const g = {};
  for (const w of arr) { const k = w.split('').sort().join(''); (g[k] ||= []).push(w); }
  return Object.values(g);
}

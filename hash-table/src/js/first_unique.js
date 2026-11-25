// First Unique Character — implementasi JavaScript

export function first_unique(...args) {
  const [s] = args; const c = {};
  for (const ch of s) c[ch] = (c[ch]||0)+1;
  for (let i=0;i<s.length;i++) if (c[s[i]]===1) return i;
  return -1;
}

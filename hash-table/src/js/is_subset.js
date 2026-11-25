// Subset Check — implementasi JavaScript

export function is_subset(...args) {
  const [a,b] = args; const cb = {};
  for (const x of b) cb[x] = (cb[x]||0)+1;
  for (const x of a) { cb[x] = (cb[x]||0)-1; if (cb[x] < 0) return false; }
  return true;
}

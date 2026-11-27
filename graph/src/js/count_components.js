// Jumlah Komponen Terhubung — implementasi JavaScript

export function count_components(...args) {
  const [g] = args; const seen = new Set(); let comps = 0;
  for (const s of Object.keys(g)) {
    if (seen.has(s)) continue; comps++;
    const stack = [s];
    while (stack.length) { const u = stack.pop(); if (seen.has(u)) continue; seen.add(u); stack.push(...(g[u]||[])); }
  }
  return comps;
}

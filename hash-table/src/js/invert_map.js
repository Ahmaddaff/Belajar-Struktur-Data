// Balik Pasangan Kunci-Nilai — implementasi JavaScript

export function invert_map(...args) {
  const [d] = args; const out = {};
  for (const [k,v] of Object.entries(d)) out[v] = k;
  return out;
}

// Frekuensi Kemunculan — implementasi JavaScript

export function freq_count(...args) {
  const [arr] = args; const m = {};
  for (const x of arr) m[x] = (m[x] || 0) + 1;
  return m;
}

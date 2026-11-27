// Deteksi Siklus (Undirected) — implementasi JavaScript

export function has_cycle_undirected(...args) {
  const [g] = args; const seen = new Set();
  const go = (u,p) => { seen.add(u);
    for (const v of g[u]||[]) if (v!==p && (seen.has(v) || go(v,u))) return true;
    return false; };
  return Object.keys(g).some(u => !seen.has(u) && go(u, null));
}

// Topological Sort (Kahn) — implementasi JavaScript

export function topo_sort(...args) {
  const [g] = args; const indeg = {};
  for (const u of Object.keys(g)) indeg[u] = 0;
  for (const u of Object.keys(g)) for (const v of g[u]) indeg[v] = (indeg[v]||0)+1;
  const q = Object.keys(indeg).filter(u => indeg[u]===0), out = [];
  while (q.length) { const u = q.shift(); out.push(u);
    for (const v of g[u]||[]) if (--indeg[v] === 0) q.push(v); }
  return out;
}

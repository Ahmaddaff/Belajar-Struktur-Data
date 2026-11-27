// Derajat Tiap Vertex — implementasi JavaScript

export function degree(...args) {
  const [g] = args; const deg = {};
  for (const u of Object.keys(g)) deg[u] = 0;
  for (const [u,adj] of Object.entries(g)) { deg[u] += adj.length; for (const v of adj) deg[v] = (deg[v]||0)+1; }
  return deg;
}

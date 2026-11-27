// Jalur Terpendek (Bobot Sama) — implementasi JavaScript

export function shortest_path_bfs(...args) {
  const [g,s,t] = args; const dist = {[s]:0}, q = [s];
  while (q.length) { const u = q.shift();
    for (const v of g[u]||[]) if (!(v in dist)) { dist[v] = dist[u]+1; q.push(v); } }
  return t in dist ? dist[t] : -1;
}

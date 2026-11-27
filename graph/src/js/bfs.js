// Breadth-First Search — implementasi JavaScript

export function bfs(...args) {
  const [g, start] = args; const seen = new Set([start]), order = [], q = [start];
  while (q.length) {
    const u = q.shift(); order.push(u);
    for (const v of g[u] || []) if (!seen.has(v)) { seen.add(v); q.push(v); }
  }
  return order;
}

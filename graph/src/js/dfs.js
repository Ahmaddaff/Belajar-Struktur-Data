// Depth-First Search — implementasi JavaScript

export function dfs(...args) {
  const [g, start] = args; const seen = new Set(), order = [];
  const go = u => { if (seen.has(u)) return; seen.add(u); order.push(u); (g[u]||[]).forEach(go); };
  go(start); return order;
}

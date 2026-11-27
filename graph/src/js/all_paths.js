// Semua Jalur Sumber→Tujuan — implementasi JavaScript

export function all_paths(...args) {
  const [g,s,t] = args; const out = [];
  const go = (u,path) => { if (u===t) { out.push([...path]); return; }
    for (const v of g[u]||[]) if (!path.includes(v)) go(v, [...path, v]); };
  go(s, [s]); return out;
}

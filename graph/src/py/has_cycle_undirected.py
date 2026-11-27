"""Deteksi Siklus (Undirected) — implementasi Python."""


def has_cycle_undirected(*args, **kwargs):
    g = args[0]
    seen = set()
    def go(u, p):
        if u in seen: return False
        seen.add(u)
        for v in g.get(u, []):
            if v != p and (v in seen or go(v, u)): return True
        return False
    return any(go(u, None) for u in g)

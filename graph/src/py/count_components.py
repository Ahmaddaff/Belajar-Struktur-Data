"""Jumlah Komponen Terhubung — implementasi Python."""


def count_components(*args, **kwargs):
    g = args[0]
    seen, comps = set(), 0
    for s in g:
        if s in seen: continue
        comps += 1; stack = [s]
        while stack:
            u = stack.pop()
            if u in seen: continue
            seen.add(u); stack.extend(g.get(u, []))
    return comps

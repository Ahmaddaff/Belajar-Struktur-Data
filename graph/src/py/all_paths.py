"""Semua Jalur Sumber→Tujuan — implementasi Python."""


def all_paths(*args, **kwargs):
    g, s, t = args
    out = []
    def go(u, path):
        if u == t: out.append(path[:]); return
        for v in g.get(u, []):
            if v not in path: go(v, path + [v])
    go(s, [s])
    return out

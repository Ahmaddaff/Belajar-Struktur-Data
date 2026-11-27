"""Depth-First Search — implementasi Python."""


def dfs(*args, **kwargs):
    g, start = args
    seen, order = set(), []
    def go(u):
        if u in seen: return
        seen.add(u); order.append(u)
        for v in g.get(u, []): go(v)
    go(start)
    return order

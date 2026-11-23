"""Cari Nilai — implementasi Python."""


def list_find(*args, **kwargs):
    head, target = args
    cur, i = head, 0
    while cur:
        if cur.val == target: return i
        cur = cur.next; i += 1
    return -1

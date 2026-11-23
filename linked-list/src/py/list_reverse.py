"""Reverse Linked List — implementasi Python."""


def list_reverse(*args, **kwargs):
    head = args[0]
    prev, cur = None, head
    while cur:
        nxt = cur.next; cur.next = prev; prev = cur; cur = nxt
    return prev

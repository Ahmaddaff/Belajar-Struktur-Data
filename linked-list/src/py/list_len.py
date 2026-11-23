"""Panjang Linked List — implementasi Python."""


def list_len(*args, **kwargs):
    node = args[0]
    n = 0
    while node:
        n += 1; node = node.next
    return n

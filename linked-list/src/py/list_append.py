"""Append Node — implementasi Python."""


def list_append(*args, **kwargs):
    head, val = args
    node = Node(val)
    if not head: return node
    cur = head
    while cur.next: cur = cur.next
    cur.next = node
    return head

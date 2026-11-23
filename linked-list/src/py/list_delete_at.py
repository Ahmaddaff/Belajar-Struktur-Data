"""Hapus Node pada Indeks — implementasi Python."""


def list_delete_at(*args, **kwargs):
    head, idx = args
    if not head: return None
    if idx == 0: return head.next
    cur, i = head, 0
    while cur and i < idx - 1: cur = cur.next; i += 1
    if cur and cur.next: cur.next = cur.next.next
    return head

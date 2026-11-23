"""Detect Cycle (Floyd) — implementasi Python."""


def list_has_cycle(*args, **kwargs):
    head = args[0]
    slow = fast = head
    while fast and fast.next:
        slow = slow.next; fast = fast.next.next
        if slow is fast: return True
    return False

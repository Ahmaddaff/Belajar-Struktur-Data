"""Middle Node (Fast & Slow) — implementasi Python."""


def list_middle(*args, **kwargs):
    head = args[0]
    slow = fast = head
    while fast and fast.next:
        slow = slow.next; fast = fast.next.next
    return slow

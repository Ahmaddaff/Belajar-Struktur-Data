"""Bangun List dari Array — implementasi Python."""


def list_from_array(*args, **kwargs):
    arr = args[0]
    head = None
    for v in reversed(arr):
        head = Node(v, head)
    return head

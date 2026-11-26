"""Nilai Minimum BST — implementasi Python."""


def bst_min(*args, **kwargs):
    node = args[0]
    if not node: return None
    while node.left: node = node.left
    return node.val

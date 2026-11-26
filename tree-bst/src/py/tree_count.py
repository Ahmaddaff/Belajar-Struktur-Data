"""Jumlah Node — implementasi Python."""


def tree_count(*args, **kwargs):
    node = args[0]
    if not node: return 0
    return 1 + tree_count(node.left) + tree_count(node.right)

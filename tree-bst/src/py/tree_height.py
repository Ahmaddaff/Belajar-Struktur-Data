"""Tinggi Pohon — implementasi Python."""


def tree_height(*args, **kwargs):
    node = args[0]
    if not node: return 0
    return 1 + max(tree_height(node.left), tree_height(node.right))

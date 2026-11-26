"""Traversal Preorder — implementasi Python."""


def preorder(*args, **kwargs):
    node = args[0]
    return [] if not node else [node.val] + preorder(node.left) + preorder(node.right)

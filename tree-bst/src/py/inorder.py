"""Traversal Inorder — implementasi Python."""


def inorder(*args, **kwargs):
    node = args[0]
    return [] if not node else inorder(node.left) + [node.val] + inorder(node.right)

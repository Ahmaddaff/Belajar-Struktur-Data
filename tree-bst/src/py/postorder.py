"""Traversal Postorder — implementasi Python."""


def postorder(*args, **kwargs):
    node = args[0]
    return [] if not node else postorder(node.left) + postorder(node.right) + [node.val]

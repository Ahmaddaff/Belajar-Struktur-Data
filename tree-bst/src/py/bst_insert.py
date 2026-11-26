"""Sisip ke BST — implementasi Python."""


def bst_insert(*args, **kwargs):
    node, val = args
    if not node: return Node(val)
    if val < node.val: node.left = bst_insert(node.left, val)
    else: node.right = bst_insert(node.right, val)
    return node

"""Cari di BST — implementasi Python."""


def bst_search(*args, **kwargs):
    node, key = args
    while node:
        if key == node.val: return True
        node = node.left if key < node.val else node.right
    return False

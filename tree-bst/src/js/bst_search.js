// Cari di BST — implementasi JavaScript

export function bst_search(...args) {
  let [node, key] = args;
  while (node) {
    if (key === node.val) return true;
    node = key < node.val ? node.left : node.right;
  }
  return false;
}

// Nilai Minimum BST — implementasi JavaScript

export function bst_min(...args) {
  let [node] = args;
  if (!node) return null;
  while (node.left) node = node.left;
  return node.val;
}

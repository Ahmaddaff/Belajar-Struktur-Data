// Sisip ke BST — implementasi JavaScript

export function bst_insert(...args) {
  const [node, val] = args;
  if (!node) return { val, left: null, right: null };
  if (val < node.val) node.left = bst_insert(node.left, val);
  else node.right = bst_insert(node.right, val);
  return node;
}

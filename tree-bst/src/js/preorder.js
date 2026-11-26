// Traversal Preorder — implementasi JavaScript

export function preorder(...args) {
  const [node] = args;
  return node ? [node.val, ...preorder(node.left), ...preorder(node.right)] : [];
}

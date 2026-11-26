// Traversal Inorder — implementasi JavaScript

export function inorder(...args) {
  const [node] = args;
  return node ? [...inorder(node.left), node.val, ...inorder(node.right)] : [];
}

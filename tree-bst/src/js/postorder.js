// Traversal Postorder — implementasi JavaScript

export function postorder(...args) {
  const [node] = args;
  return node ? [...postorder(node.left), ...postorder(node.right), node.val] : [];
}

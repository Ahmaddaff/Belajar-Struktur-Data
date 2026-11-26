// Tinggi Pohon — implementasi JavaScript

export function tree_height(...args) {
  const [node] = args;
  if (!node) return 0;
  return 1 + Math.max(tree_height(node.left), tree_height(node.right));
}

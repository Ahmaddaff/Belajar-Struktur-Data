// Jumlah Node — implementasi JavaScript

export function tree_count(...args) {
  const [node] = args;
  if (!node) return 0;
  return 1 + tree_count(node.left) + tree_count(node.right);
}

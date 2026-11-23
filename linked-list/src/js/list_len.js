// Panjang Linked List — implementasi JavaScript

export function list_len(...args) {
  let [node] = args, n = 0;
  while (node) { n++; node = node.next; }
  return n;
}

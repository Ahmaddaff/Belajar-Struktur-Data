// Reverse Linked List — implementasi JavaScript

export function list_reverse(...args) {
  let [cur] = args, prev = null;
  while (cur) { const nxt = cur.next; cur.next = prev; prev = cur; cur = nxt; }
  return prev;
}

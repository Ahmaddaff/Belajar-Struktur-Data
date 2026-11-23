// Append Node — implementasi JavaScript

export function list_append(...args) {
  const [head, val] = args;
  const node = { val, next: null };
  if (!head) return node;
  let cur = head;
  while (cur.next) cur = cur.next;
  cur.next = node; return head;
}

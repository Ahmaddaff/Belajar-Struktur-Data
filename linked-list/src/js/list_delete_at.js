// Hapus Node pada Indeks — implementasi JavaScript

export function list_delete_at(...args) {
  const [head, idx] = args;
  if (!head) return null;
  if (idx === 0) return head.next;
  let cur = head, i = 0;
  while (cur && i < idx - 1) { cur = cur.next; i++; }
  if (cur && cur.next) cur.next = cur.next.next;
  return head;
}

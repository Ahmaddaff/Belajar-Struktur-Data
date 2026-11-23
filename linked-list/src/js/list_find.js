// Cari Nilai — implementasi JavaScript

export function list_find(...args) {
  let [cur, target] = args, i = 0;
  while (cur) { if (cur.val === target) return i; cur = cur.next; i++; }
  return -1;
}

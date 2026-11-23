// Middle Node (Fast & Slow) — implementasi JavaScript

export function list_middle(...args) {
  let [slow, fast] = [args[0], args[0]];
  while (fast && fast.next) { slow = slow.next; fast = fast.next.next; }
  return slow;
}

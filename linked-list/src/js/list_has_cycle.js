// Detect Cycle (Floyd) — implementasi JavaScript

export function list_has_cycle(...args) {
  let slow = args[0], fast = args[0];
  while (fast && fast.next) {
    slow = slow.next; fast = fast.next.next;
    if (slow === fast) return true;
  }
  return false;
}

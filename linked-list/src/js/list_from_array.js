// Bangun List dari Array — implementasi JavaScript

export function list_from_array(...args) {
  const [arr] = args;
  let head = null;
  for (let i = arr.length - 1; i >= 0; i--) head = { val: arr[i], next: head };
  return head;
}

// Enqueue — implementasi JavaScript

export function queue_enqueue(...args) {
  const [q, val] = args;
  q.push(val); return q;
}

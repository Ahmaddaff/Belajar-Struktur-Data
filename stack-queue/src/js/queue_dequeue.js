// Dequeue — implementasi JavaScript

export function queue_dequeue(...args) {
  const [q] = args;
  return q.length ? [q.shift(), q] : [null, []];
}

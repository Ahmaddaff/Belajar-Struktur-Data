// Pop dari Stack — implementasi JavaScript

export function stack_pop(...args) {
  const [stack] = args;
  return stack.length ? stack.pop() : null;
}

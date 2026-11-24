// Push ke Stack — implementasi JavaScript

export function stack_push(...args) {
  const [stack, val] = args;
  stack.push(val); return stack;
}

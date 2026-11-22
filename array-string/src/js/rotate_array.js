// Rotate Array — implementasi JavaScript

export function rotate_array(...args) {
  const [nums, k] = args;
  const n = nums.length;
  if (!n) return nums;
  const r = k % n;
  nums.unshift(...nums.splice(n - r));
  return nums;
}

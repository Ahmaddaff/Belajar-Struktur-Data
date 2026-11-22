// Remove Duplicates Sorted — implementasi JavaScript

export function remove_duplicates(...args) {
  const [nums] = args;
  if (!nums.length) return 0;
  let w = 1;
  for (let r = 1; r < nums.length; r++)
    if (nums[r] !== nums[w-1]) { nums[w++] = nums[r]; }
  return w;
}

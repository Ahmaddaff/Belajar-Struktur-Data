// Range Sum Query (Prefix Sum) — implementasi JavaScript

export function prefix_sum(...args) {
  const [nums, l, r] = args;
  const pref = [0];
  for (const v of nums) pref.push(pref[pref.length-1] + v);
  return pref[r+1] - pref[l];
}

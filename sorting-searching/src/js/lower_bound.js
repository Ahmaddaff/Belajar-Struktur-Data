// Lower Bound — implementasi JavaScript

export function lower_bound(...args) {
  const [arr, target] = args; let lo=0, hi=arr.length;
  while (lo<hi) { const mid=(lo+hi)>>1; if (arr[mid]<target) lo=mid+1; else hi=mid; }
  return lo;
}

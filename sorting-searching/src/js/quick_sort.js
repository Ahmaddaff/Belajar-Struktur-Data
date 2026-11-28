// Quick Sort — implementasi JavaScript

export function quick_sort(...args) {
  const arr = [...args[0]];
  if (arr.length <= 1) return arr;
  const p = arr[arr.length>>1];
  const left = arr.filter(x=>x<p), mid = arr.filter(x=>x===p), right = arr.filter(x=>x>p);
  return [...quick_sort(left), ...mid, ...quick_sort(right)];
}

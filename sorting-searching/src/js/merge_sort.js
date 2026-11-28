// Merge Sort — implementasi JavaScript

export function merge_sort(...args) {
  const arr = [...args[0]];
  if (arr.length <= 1) return arr;
  const m = arr.length >> 1, a = merge_sort(arr.slice(0,m)), b = merge_sort(arr.slice(m));
  const out = []; let i=0,j=0;
  while (i<a.length && j<b.length) out.push(a[i]<=b[j]?a[i++]:b[j++]);
  return out.concat(a.slice(i), b.slice(j));
}

// Cek Array Terurut — implementasi JavaScript

export function is_sorted(...args) {
  const [arr] = args;
  for (let i=0;i<arr.length-1;i++) if (arr[i] > arr[i+1]) return false;
  return true;
}

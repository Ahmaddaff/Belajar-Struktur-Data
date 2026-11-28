// Bubble Sort — implementasi JavaScript

export function bubble_sort(...args) {
  const arr = [...args[0]];
  for (let i=0;i<arr.length;i++) for (let j=0;j<arr.length-1-i;j++)
    if (arr[j] > arr[j+1]) [arr[j],arr[j+1]] = [arr[j+1],arr[j]];
  return arr;
}

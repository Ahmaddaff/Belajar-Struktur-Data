// Selection Sort — implementasi JavaScript

export function selection_sort(...args) {
  const arr = [...args[0]];
  for (let i=0;i<arr.length;i++) { let m=i;
    for (let j=i+1;j<arr.length;j++) if (arr[j]<arr[m]) m=j;
    [arr[i],arr[m]] = [arr[m],arr[i]]; }
  return arr;
}

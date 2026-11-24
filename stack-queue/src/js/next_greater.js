// Next Greater Element — implementasi JavaScript

export function next_greater(...args) {
  const [arr] = args;
  const res = Array(arr.length).fill(-1), st = [];
  for (let i=0;i<arr.length;i++) {
    while (st.length && arr[st[st.length-1]] < arr[i]) res[st.pop()] = arr[i];
    st.push(i);
  }
  return res;
}

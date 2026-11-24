// Valid Parentheses — implementasi JavaScript

export function valid_parentheses(...args) {
  const [s] = args; const pairs = {')':'(',']':'[','}':'{'};
  const st = [];
  for (const c of s) {
    if (Object.values(pairs).includes(c)) st.push(c);
    else if (pairs[c]) { if (!st.length || st.pop() !== pairs[c]) return false; }
  }
  return st.length === 0;
}

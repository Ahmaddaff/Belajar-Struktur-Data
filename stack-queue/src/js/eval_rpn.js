// Evaluate Reverse Polish Notation — implementasi JavaScript

export function eval_rpn(...args) {
  const [toks] = args; const st = [];
  for (const t of toks) {
    if (['+','-','*','/'].includes(t)) {
      const b = st.pop(), a = st.pop();
      st.push(t==='/'?Math.trunc(a/b):t==='+'?a+b:t==='-'?a-b:a*b);
    } else st.push(Number(t));
  }
  return st[0];
}

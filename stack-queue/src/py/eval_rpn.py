"""Evaluate Reverse Polish Notation — implementasi Python."""


def eval_rpn(*args, **kwargs):
    toks = args[0]
    st = []
    for t in toks:
        if t in '+-*/' and len(t) == 1:
            b, a = st.pop(), st.pop()
            st.append(int(a / b) if t == '/' else a+b if t=='+' else a-b if t=='-' else a*b)
        else: st.append(int(t))
    return st[0]

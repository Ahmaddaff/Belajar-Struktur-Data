"""Valid Parentheses — implementasi Python."""


def valid_parentheses(*args, **kwargs):
    s = args[0]
    pairs = {')':'(', ']':'[', '}':'{'}
    st = []
    for c in s:
        if c in pairs.values(): st.append(c)
        elif c in pairs:
            if not st or st.pop() != pairs[c]: return False
    return not st

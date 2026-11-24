"""Next Greater Element — implementasi Python."""


def next_greater(*args, **kwargs):
    arr = args[0]
    res, st = [-1]*len(arr), []
    for i, v in enumerate(arr):
        while st and arr[st[-1]] < v: res[st.pop()] = v
        st.append(i)
    return res

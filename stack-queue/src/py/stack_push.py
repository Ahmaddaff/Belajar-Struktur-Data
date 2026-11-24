"""Push ke Stack — implementasi Python."""


def stack_push(*args, **kwargs):
    stack, val = args
    stack.append(val)
    return stack

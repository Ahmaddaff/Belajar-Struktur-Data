"""Pop dari Stack — implementasi Python."""


def stack_pop(*args, **kwargs):
    stack = args[0]
    return stack.pop() if stack else None

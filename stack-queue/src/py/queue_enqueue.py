"""Enqueue — implementasi Python."""


def queue_enqueue(*args, **kwargs):
    q, val = args
    q.append(val)
    return q

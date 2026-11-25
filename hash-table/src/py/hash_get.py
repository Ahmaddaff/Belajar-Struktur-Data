"""Aman Ambil Nilai — implementasi Python."""


def hash_get(*args, **kwargs):
    d, key, default = args
    return d.get(key, default)

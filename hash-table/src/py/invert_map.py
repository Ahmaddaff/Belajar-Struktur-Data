"""Balik Pasangan Kunci-Nilai — implementasi Python."""


def invert_map(*args, **kwargs):
    d = args[0]
    return {v: k for k, v in d.items()}

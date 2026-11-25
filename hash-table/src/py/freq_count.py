"""Frekuensi Kemunculan — implementasi Python."""


def freq_count(*args, **kwargs):
    from collections import Counter
    return dict(Counter(args[0]))

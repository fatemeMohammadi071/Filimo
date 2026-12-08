"""A small, deterministic token counter for this project.

Every model has its own tokenizer, and none of them is needed here: this counter is
close enough for budgeting a conversation and always gives the same numbers.
"""

from __future__ import annotations

import math
import re

_PIECE = re.compile(r"\w+|[^\w\s]")


def count_tokens(text: str | None) -> int:
    """A word costs one token for every four characters (rounded up); a punctuation mark costs one."""
    total = 0
    for piece in _PIECE.findall(text or ""):
        if piece[0].isalnum() or piece[0] == "_":
            total += math.ceil(len(piece) / 4)
        else:
            total += 1
    return total

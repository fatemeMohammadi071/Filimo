"""How many tokens one message and one whole chat request take."""

from __future__ import annotations

from tokenizer import count_tokens

MESSAGE_OVERHEAD = 4
REPLY_PRIMING = 3


def message_tokens(message: dict) -> int:
    # TODO: step 1
    raise NotImplementedError


def conversation_tokens(messages: list[dict]) -> int:
    # TODO: step 2
    raise NotImplementedError

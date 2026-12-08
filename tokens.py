"""How many tokens one message and one whole chat request take."""

from __future__ import annotations

from tokenizer import count_tokens

MESSAGE_OVERHEAD = 4
REPLY_PRIMING = 3


def message_tokens(message: dict) -> int:
    content = message.get("content") or ""
    return count_tokens(content) + MESSAGE_OVERHEAD


def conversation_tokens(messages: list[dict]) -> int:
    total = sum(message_tokens(message) for message in messages)
    return total + REPLY_PRIMING


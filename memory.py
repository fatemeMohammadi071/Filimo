"""Conversation memory for Filimo's movie assistant: keep the chat inside the context window."""

from __future__ import annotations

from tokens import conversation_tokens


class ContextOverflowError(Exception):
    """Even the system messages and the newest turn do not fit in the prompt budget."""

    def __init__(self, needed: int, available: int):
        super().__init__(f"needs {needed} tokens but only {available} are available")
        self.needed = needed
        self.available = available


def split_turns(messages: list[dict]) -> tuple[list[dict], list[list[dict]]]:
    system_messages = []
    turns = []
    current_turn = []

    for message in messages:
        role = message.get("role")

        if role == "system":
            system_messages.append(message)

        elif role == "user":
            if current_turn:
                turns.append(current_turn)

            current_turn = [message]

        elif role == "assistant":
            current_turn.append(message)

    if current_turn:
        turns.append(current_turn)

    return system_messages, turns


def fit_history(messages: list[dict], context_window: int, reply_budget: int) -> list[dict]:
    # TODO: steps 4 and 5
    raise NotImplementedError


def budget_report(original: list[dict], kept: list[dict], context_window: int, reply_budget: int) -> dict:
    # TODO: step 6
    raise NotImplementedError

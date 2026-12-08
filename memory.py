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
    prompt_budget = context_window - reply_budget

    system_messages, turns = split_turns(messages)

    last_turn = turns[-1] if turns else []

    minimum_messages = system_messages + last_turn

    required_tokens = conversation_tokens(minimum_messages)

    if required_tokens > prompt_budget:
        raise ContextOverflowError(required_tokens, prompt_budget)

    selected_turns = [last_turn] if last_turn else []

    for turn in reversed(turns[:-1]):
        candidate = turn + [message for selected in selected_turns for message in selected]

        candidate_messages = system_messages + candidate

        if conversation_tokens(candidate_messages) > prompt_budget:
            break

        selected_turns.insert(0, turn)

    result = system_messages + [
        message
        for turn in selected_turns
        for message in turn
    ]

    return result



def budget_report(original: list[dict], kept: list[dict], context_window: int, reply_budget: int) -> dict:
    prompt_tokens = conversation_tokens(kept)

    _, original_turns = split_turns(original)
    _, trimmed_turns = split_turns(kept)

    return {
        "prompt_tokens": prompt_tokens,
        "reply_budget": reply_budget,
        "free_tokens": context_window - reply_budget - prompt_tokens,
        "kept_messages": len(kept),
        "dropped_messages": len(original) - len(kept),
        "dropped_turns": len(original_turns) - len(trimmed_turns)
    }

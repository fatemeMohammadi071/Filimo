"""Trim conversation.json so it fits the model's context window, save it and print the budget.

    python main.py
"""

from __future__ import annotations

import json
from pathlib import Path

from memory import budget_report, fit_history

HERE = Path(__file__).resolve().parent
CONTEXT_WINDOW = 1024
REPLY_BUDGET = 256


def run(conversation_path: Path = HERE / "conversation.json", output_path: Path = HERE / "trimmed.json") -> dict:
    messages = json.loads(Path(conversation_path).read_text(encoding="utf-8"))
    kept = fit_history(messages, CONTEXT_WINDOW, REPLY_BUDGET)
    Path(output_path).write_text(json.dumps(kept, ensure_ascii=False, indent=2), encoding="utf-8")
    return budget_report(messages, kept, CONTEXT_WINDOW, REPLY_BUDGET)


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))

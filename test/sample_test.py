import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from tokens import conversation_tokens, message_tokens  # noqa: E402
from memory import ContextOverflowError, budget_report, fit_history, split_turns  # noqa: E402


def m(role, n):
    """A message whose content costs exactly n tokens (every «کتاب» is one token)."""
    return {"role": role, "content": " ".join(["کتاب"] * n)}


SYSTEM = m("system", 6)
GREETING = m("assistant", 6)
Q1, A1 = m("user", 6), m("assistant", 6)
Q2 = m("user", 6)
CHAT = [SYSTEM, GREETING, Q1, A1, Q2]


class SampleTests(unittest.TestCase):
    def test_step1_message_tokens(self):
        self.assertEqual(message_tokens(m("user", 10)), 14)

    def test_step2_conversation_tokens(self):
        self.assertEqual(conversation_tokens([m("system", 5), m("user", 10)]), 26)

    def test_step3_split_turns(self):
        self.assertEqual(tuple(split_turns(CHAT)), ([SYSTEM], [[GREETING], [Q1, A1], [Q2]]))

    def test_step4_fit_history_keeps_minimum_or_raises(self):
        self.assertEqual(fit_history(CHAT, context_window=40, reply_budget=10), [SYSTEM, Q2])
        with self.assertRaises(ContextOverflowError):
            fit_history(CHAT, context_window=30, reply_budget=10)

    def test_step5_fit_history_adds_older_turns(self):
        self.assertEqual(fit_history(CHAT, context_window=53, reply_budget=10), [SYSTEM, Q1, A1, Q2])

    def test_step6_budget_report_and_main(self):
        kept = [SYSTEM, Q1, A1, Q2]
        report = budget_report(CHAT, kept, 53, 10)
        self.assertEqual(report["dropped_turns"], 1)
        self.assertEqual(report["free_tokens"], 0)
        import main
        with tempfile.TemporaryDirectory() as tmp:
            main.run(output_path=Path(tmp) / "trimmed.json")
            trimmed = json.loads((Path(tmp) / "trimmed.json").read_text(encoding="utf-8"))
        self.assertEqual(trimmed[0]["role"], "system")


if __name__ == "__main__":
    unittest.main()

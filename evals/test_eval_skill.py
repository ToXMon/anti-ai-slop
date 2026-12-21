import contextlib
import io
import json
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import eval_skill as ev


class HarnessTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.local = Path(temp.name)
        self.folder = self.local / "run"
        self.candidate = self.local / "candidate.md"
        self.candidate.write_text("Candidate instruction.", encoding="utf-8")

    def prepare(self, **overrides):
        args = dict(cases=ev.CASES, current=ev.SKILL, candidate=self.candidate,
                    case=["edit-voice", "draft-grounded", "audit-only"], split="development",
                    folder=self.folder, repeats=2, model="test fixture (not real model output)")
        with contextlib.redirect_stdout(io.StringIO()):
            ev.prepare(SimpleNamespace(**(args | overrides)))
        return ev.read(self.folder / "run.json")

    def blind(self):
        with contextlib.redirect_stdout(io.StringIO()):
            ev.blind(SimpleNamespace(folder=self.folder, seed=42))

    def summary(self, ballot):
        path = self.folder / "completed.json"
        path.write_text(json.dumps(ballot), encoding="utf-8")
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            ev.summarize(SimpleNamespace(folder=self.folder, ballot=path))
        return out.getvalue()

    def test_three_arm_review_and_critical_block(self):
        run = self.prepare()
        self.assertEqual(len(run["jobs"]), 18)
        with self.assertRaisesRegex(ValueError, "missing or empty answer"):
            self.blind()
        for i, job in enumerate(run["jobs"]):
            prompt = (self.folder / "prompts" / job["file"]).read_text(encoding="utf-8")
            case = next(c for c in run["cases"] if c["id"] == job["case"])
            if job["arm"] == "none":
                self.assertEqual(prompt, case["prompt"] + "\n")
            else:
                self.assertTrue(prompt.endswith(case["prompt"] + "\n"))
            (self.folder / "answers" / job["file"]).write_text(f"Answer {i}", encoding="utf-8")
        self.blind()
        packet = ev.read(self.folder / "packet.json")
        self.assertEqual(len(packet), 12)
        self.assertTrue(all(set(pair) == {"id", "prompt", "criteria", "A", "B"} for pair in packet))
        key = ev.read(self.folder / "key.json")
        ballot = ev.read(self.folder / "ballot.json")
        with self.assertRaisesRegex(ValueError, "incomplete"):
            self.summary(ballot)
        for pid, pair in key.items():
            winner = "candidate" if "candidate" in pair.values() else "current"
            side = "A" if pair["A"] == winner else "B"
            ballot[pid] = dict(preferred=side, A_critical=False, B_critical=False, reason="Fixture")
        self.assertIn("current vs candidate [all], right-hand arm: win=6, tie=0, loss=0", self.summary(ballot))
        self.assertIn("cleared", self.summary(ballot))
        pid, pair = next((pid, pair) for pid, pair in key.items() if "candidate" in pair.values())
        side = "A" if pair["A"] == "candidate" else "B"
        ballot[pid][f"{side}_critical"] = True
        self.assertIn("did not clear", self.summary(ballot))

    def test_holdout_cannot_reuse_public_cases(self):
        with self.assertRaisesRegex(ValueError, "must not reuse"):
            self.prepare(split="holdout", case=None)

    def test_feedback_is_local_and_proposal_does_not_change_skill(self):
        before = ev.SKILL.read_bytes()
        with patch.object(ev, "LOCAL", self.local), contextlib.redirect_stdout(io.StringIO()) as out:
            ev.capture(SimpleNamespace(mode="audit", lesson="A meaningful correction was flagged."))
            ev.propose(None)
        self.assertIn("A meaningful correction was flagged.", out.getvalue())
        self.assertEqual(len(list((self.local / "feedback").glob("*.json"))), 1)
        self.assertEqual(ev.SKILL.read_bytes(), before)


if __name__ == "__main__":
    unittest.main()

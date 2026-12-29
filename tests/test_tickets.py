import importlib.util
import tempfile
import unittest
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "planning/tickets.py"
spec = importlib.util.spec_from_file_location("tickets", PATH)
tickets = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tickets)

CARD = """## [{id}] A ticket

2 h · Easy · Lab · Needs {needs}

Do it.

- [ ] **Pass** — Works.
- [ ] **Challenge** — Breaks.
- [ ] **Evidence and recovery** — Restored.

"""


class TicketsTest(unittest.TestCase):
    def load(self, *cards):
        with tempfile.TemporaryDirectory() as folder:
            (Path(folder) / "A.md").write_text("# A · Test\n\nIntro\n\n" + "".join(cards))
            return tickets.load(folder)

    def test_real_backlog_is_valid_and_every_phase_has_a_release(self):
        phases, _ = tickets.load()
        for phase in phases:
            if phase != tickets.OPTIONAL:
                self.assertIsNotNone(tickets.release_for(phase), phase)

    def test_unknown_need(self):
        with self.assertRaisesRegex(ValueError, "unknown ticket A09"):
            self.load(CARD.format(id="A01", needs="A09"))

    def test_loop(self):
        with self.assertRaisesRegex(ValueError, "loop"):
            self.load(CARD.format(id="A01", needs="A02"), CARD.format(id="A02", needs="A01"))

    def test_missing_criterion(self):
        with self.assertRaisesRegex(ValueError, "Challenge"):
            self.load(CARD.format(id="A01", needs="-").replace("**Challenge**", "**Try**"))

    def test_duplicate(self):
        with self.assertRaisesRegex(ValueError, "twice"):
            self.load(CARD.format(id="A01", needs="-") * 2)

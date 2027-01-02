"""The spot-check script must be able to say no. Run with the other tests; needs no network."""
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import check_format  # noqa: E402
import spot_check  # noqa: E402


class SpotCheck(unittest.TestCase):
    def missing(self, body: str) -> list[str]:
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "x.md"
            f.write_text(body + "\n\narXiv:1234.56789\n", encoding="utf-8")
            with mock.patch.object(spot_check.check_quotes, "fetch", lambda i: "The quick brown fox jumps over the dog."):
                return spot_check.missing_quotations(f)

    def test_finds_an_invented_quotation(self):
        self.assertEqual(self.missing('It says "the quick brown fox jumps over".'), [])
        self.assertEqual(len(self.missing('It says "zebras never gallop through purple teapots".')), 1)

    def test_batch_has_at_least_one_in_five(self):
        for start in range(0, 300, 15):
            batch = list(range(start, start + 15))
            self.assertGreaterEqual(sum(spot_check.picked(i, batch) for i in batch), 3)
            self.assertTrue(all(spot_check.picked(i, batch) for i in batch if spot_check.picked(i)))

    def test_serious_error_means_full_review_until_two_clean(self):
        rows = lambda *o: [{"author": "a", "outcome": x} for x in o]
        self.assertFalse(spot_check.on_full_review("a", rows("", "clean")))
        self.assertTrue(spot_check.on_full_review("a", rows("serious", "clean")))
        self.assertFalse(spot_check.on_full_review("a", rows("serious", "clean", "", "clean")))
        self.assertFalse(spot_check.on_full_review("b", rows("serious")))

    def test_label_is_the_one_check_format_reads(self):
        text = spot_check.stamp("# T\n\n- arxiv: 1\n\nbody\n", f"- review: {spot_check.LABEL} (submission 1)")
        self.assertEqual(check_format.field(text, "review"), check_format.NOT_REVIEWED)

    def test_nothing_may_rest_on_an_unreviewed_note(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "sources/notes").mkdir(parents=True)
            (root / "survey/x").mkdir(parents=True)
            (root / "sources/notes/1.md").write_text(f"# T\n\n- review: {spot_check.LABEL} (x)\n", encoding="utf-8")
            (root / "survey/x/a.md").write_text("see `sources/notes/1.md`\n", encoding="utf-8")
            with mock.patch.object(check_format, "ROOT", root):
                self.assertEqual(len(check_format.check_unreviewed()), 1)


if __name__ == "__main__":
    unittest.main()

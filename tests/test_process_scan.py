"""Tests for extensions/process_scan.py: the process-talk locator."""

import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location(
    "process_scan", Path(__file__).resolve().parents[1] / "extensions" / "process_scan.py"
)
ps = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ps)


def kinds(text):
    return {h[1] for h in ps.scan(text)}


def test_clean_paragraph_has_no_flags():
    text = (
        "A jury of five language models from five makers applies the rules. "
        "Each rule traces back to a criterion in the literature or to a ruling."
    )
    assert ps.scan(text) == []


def test_the_struck_draft_4_opening_shapes_are_flagged():
    text = (
        "Part A rests on rulebook v3, frozen (version 3 at `6144133e`, sha256 `88a8505d0c692ee5`). "
        "[PENDING LD: pre-registration commit] Codex's review of draft 4 found it; see `vv/audits/x.md`."
    )
    assert {"hash", "pin", "pending", "who", "path"} <= kinds(text)


def test_story_phrases():
    assert "story" in kinds("After the reviews, the rule was narrowed.")
    assert "story" in kinds("A review found two rules with a higher grade.")


def test_ordinary_words_and_numbers_pass():
    # years, counts, percentages, "decade", words of hex letters only
    text = "In 2026, 113 of 115 answers (98%) matched; a decade of added faces."
    assert ps.scan(text) == []


def test_fenced_blocks_comments_and_references_are_skipped():
    text = (
        "Plain text.\n```\ncommit 6144133e\n```\n<!-- draft 4, sha256 -->\n"
        "<!-- a\ncommit 6144133e\n-->\n## References\nCodex 2026, commit abc1234.\n"
    )
    assert ps.scan(text) == []


def test_main_reads_file_and_exits_zero(tmp_path, capsys):
    f = tmp_path / "d.md"
    f.write_text("See commit 6144133e.\n", encoding="utf-8")
    assert ps.main([str(f)]) == 0
    out = capsys.readouterr().out
    assert "| hash | 1 |" in out and "| pin | 1 |" in out


def test_main_unreadable_file_exits_two(tmp_path):
    assert ps.main([str(tmp_path / "missing.md")]) == 2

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


def _meta(text):
    return [h for h in ps.scan(text) if h[1] == "meta"]


def test_meta_catches_the_struck_plain_words_opening():
    text = (
        "This paper reports two instruments, and each result names its own: the checks of its "
        "second part ran under a pipeline's earlier codebook, partly ruled after model votes were "
        "seen, and the rulebook its first part describes is frozen but has not yet been read by the model jury."
    )
    hits = _meta(text)
    assert len(hits) == 1
    assert "This paper reports" in hits[0][2] and "has not yet been read" in hits[0][2]


def test_meta_catches_history_and_waiting():
    assert _meta("The rulebook was written on 14 December 2026 and frozen the same day.")
    assert _meta("Freezing waits on the prompt.")
    assert _meta("The promise was narrowed to an improvement after five reviews.")


def test_meta_leaves_method_and_findings_alone():
    text = (
        "A jury of five language models applies the rules. Each test article has an answer fixed "
        "when it is written. The articles come from three months of the stream (August to October 2026)."
    )
    assert _meta(text) == []


def test_meta_reports_the_whole_sentence_once():
    text = "Plain first sentence. This paper reports a case. Plain last sentence."
    hits = _meta(text)
    assert len(hits) == 1 and hits[0][3] == "This paper reports a case."

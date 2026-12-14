"""Process-talk scanner for a manuscript: a locator, never a gate.

STATUS: PROPOSED, staged in extensions/ beside formula_scan.py (DR-022's
precedent). Built 2026-12-14 after process talk came back into a paper three
times (memory gotcha log, 2026-11-14 twice and 2026-12-14): hashes, version
pins, pending markers, reviewer and session names, and the drafting history
written into the argument.

It flags lines a reader of the paper has no use for: how the paper or its
instrument was made, checked or versioned. The house voice allows present
practice, required disclosures and a plan the reader needs, so every flag is
for the author to decide. `formula-scan` cannot find this; this scan finds
only the surface forms, not a sentence that tells the story in plain words.

Kinds:
  hash      a hex string of 7 to 64 characters with a digit and a letter, or "sha256"
  pin       "commit", "version 3.1", "v3.2", "draft 4", "amendment 12", "rev. 1"
  pending   [PENDING ...], [to compute], [to write], (to draw), TODO
  who       reviewer tools and sessions: Codex, Vibe, "session", "outside-run"
  path      a backticked path with a slash or a file extension
  story     drafting-history phrases: "was reviewed", "a review found",
            "the reviewers", "we found while", "after the review", "this draft"
  meta      a sentence in plain words about the paper itself or the history of
            its instrument, shown whole: the text describing itself ("this
            paper reports", "each result names its own"), what was done when
            ("partly ruled after votes were seen", "written on 14 December"),
            what has not happened yet ("has not yet been read", "has no result
            yet", "waits on"), and changes between versions ("an earlier
            draft", "was narrowed to"). Cue phrases, so it misses some and
            flags some honest method sentences; the author decides.

Fenced code blocks, HTML comments and everything from a References heading on
are skipped. Lines inside a header block in italics (a draft's working note)
are still scanned: a working note must not reach submission either.

Usage: python extensions/process_scan.py FILE [--max N]
Exit 0 always (advisory); 2 if the file cannot be read.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

PATTERNS: dict[str, list[re.Pattern[str]]] = {
    "hash": [
        re.compile(r"\b(?=[0-9a-f]*\d)(?=[0-9a-f]*[a-f])[0-9a-f]{7,64}\b"),
        re.compile(r"\bsha-?256\b", re.I),
    ],
    "pin": [
        re.compile(r"\bcommits?\b", re.I),
        re.compile(r"\bversions? \d+(\.\d+)+\b", re.I),
        re.compile(r"\bv\d+\.\d+(\.\d+)?\b"),
        re.compile(r"\bdrafts? \d+\b", re.I),
        re.compile(r"\bamendments? \d+\b", re.I),
        re.compile(r"\brev(ision)?\.? \d+\b", re.I),
    ],
    "pending": [
        re.compile(r"\[(PENDING|to compute|to write|to build|to draw)[^\]]*\]", re.I),
        re.compile(r"\((to draw|to write)\)", re.I),
        re.compile(r"\bTODO\b"),
    ],
    "who": [
        re.compile(r"\b(Codex|Vibe|outside-run)\b"),
        re.compile(r"\bsessions?\b", re.I),
    ],
    "path": [
        re.compile(r"`[^`\s]*(/[^`\s]+|\.(md|py|yaml|yml|json|jsonl|txt|tex|pdf|svg))`"),
    ],
    "story": [
        re.compile(r"\b(was|were) reviewed\b", re.I),
        re.compile(r"\ba review (found|showed|caught)\b", re.I),
        re.compile(r"\bthe reviewers?\b", re.I),
        re.compile(r"\bwe found while\b", re.I),
        re.compile(r"\bafter (the|a|its) reviews?\b", re.I),
        re.compile(r"\bthis draft\b", re.I),
    ],
}

MONTHS = "January|February|March|April|May|June|July|August|September|October|November|December"
META: list[re.Pattern[str]] = [
    # the text describing itself
    re.compile(r"\bthis (paper|article|study|draft|section|note) (reports|describes|names|presents|"
               r"rests|keeps|uses|records|states|has|is built|was|offers|proposes)\b", re.I),
    re.compile(r"\b(each|every) (result|figure|claim|number) names\b", re.I),
    re.compile(r"\b(names|name) (its|their) own\b", re.I),
    re.compile(r"\bthe paper'?s? (own )?(history|drafts?|versions?)\b", re.I),
    # what was done when, to the instrument
    re.compile(r"\b(ruled|settled|changed|written|added|decided|frozen|reworded) after\b", re.I),
    re.compile(r"\bafter (jury|model|the) (votes|rows|output|reads?) (were|was|had been) seen\b", re.I),
    re.compile(r"\b(written|frozen|ruled|reviewed|built|drafted) on \d{1,2} (" + MONTHS + r")( \d{4})?\b", re.I),
    re.compile(r"\bthe same (day|afternoon|morning|evening|week)\b", re.I),
    re.compile(r"\bin one (day|afternoon)\b", re.I),
    # what has not happened yet
    re.compile(r"\bha(s|ve) not (yet )?(been )?(read|run|applied|tested|written|drawn|computed|reported|frozen)\b", re.I),
    re.compile(r"\bnot yet (read|run|applied|tested|written|drawn|computed|reported|frozen|available)\b", re.I),
    re.compile(r"\bha(s|ve) no (jury )?results? yet\b", re.I),
    re.compile(r"\b(waits|wait|waiting) (on|for)\b", re.I),
    re.compile(r"\b(is|are) (to be|still to be) (written|drawn|computed|built|run|released|added)\b", re.I),
    # changes between versions
    re.compile(r"\b(an |the )?(earlier|previous|first|later|next) (draft|version|round|read)s?\b", re.I),
    re.compile(r"\bwas (narrowed|widened|softened|lowered|raised|renamed|moved|replaced|rewritten|reworded) (to|into|by|from)\b", re.I),
    re.compile(r"\b(then|later) (we|the rule writer|the owner|a reviewer)\b", re.I),
]
SENTENCE_END = re.compile(r"(?<=[.!?])\s+(?=[A-Z*\[(])")

KINDS = [*PATTERNS, "meta"]

REFERENCES = re.compile(r"^\s*(#+\s*|\\section\*?\{)\s*(References|Bibliography)\b", re.I)


def scan(text: str) -> list[tuple[int, str, str, str]]:
    """Return (line number, kind, match, line) for every flag."""
    hits = []
    in_fence = False
    in_comment = False
    for n, line in enumerate(text.splitlines(), 1):
        if REFERENCES.match(line):
            break
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        body = line
        if in_comment:
            if "-->" not in body:
                continue
            body = body.split("-->", 1)[1]
            in_comment = False
        body = re.sub(r"<!--.*?-->", "", body)
        if "<!--" in body:
            body = body.split("<!--", 1)[0]
            in_comment = True
        for kind, pats in PATTERNS.items():
            for p in pats:
                for m in p.finditer(body):
                    hits.append((n, kind, m.group(0), line.strip()))
        for sent in SENTENCE_END.split(body):
            cues = [m.group(0) for p in META for m in p.finditer(sent)]
            if cues:
                hits.append((n, "meta", "; ".join(dict.fromkeys(cues)), sent.strip()))
    return hits


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("file")
    ap.add_argument("--max", type=int, default=12, help="lines shown per kind (default 12)")
    a = ap.parse_args(argv)
    try:
        text = Path(a.file).read_text(encoding="utf-8")
    except OSError as e:
        print(f"process-scan: cannot read {a.file}: {e}", file=sys.stderr)
        return 2
    hits = scan(text)
    print(f"# Process scan: {a.file}\n")
    if not hits:
        print("No process talk located. Reading is still the only check for the plain-words story.")
        return 0
    print("| Kind | Flags | Lines |\n|---|---|---|")
    for kind in KINDS:
        ks = [h for h in hits if h[1] == kind]
        if ks:
            lines = sorted({h[0] for h in ks})
            print(f"| {kind} | {len(ks)} | {', '.join(map(str, lines[:20]))}{' ...' if len(lines) > 20 else ''} |")
    for kind in KINDS:
        ks = [h for h in hits if h[1] == kind]
        if not ks:
            continue
        print(f"\n## {kind}\n")
        for n, _, match, line in ks[: a.max]:
            width = 400 if kind == "meta" else 110
            snippet = line if len(line) <= width else line[: width - 3] + "..."
            print(f"- {n}: `{match}`: {snippet}")
        if len(ks) > a.max:
            print(f"- ... {len(ks) - a.max} more")
    print("\nEvery flag is the author's call: keep present practice, required disclosures and plans the reader needs; "
          "move provenance to the V&V record.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

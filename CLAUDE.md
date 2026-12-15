# Agent-Ready Papers

**Status: development stopped 2026-11-17.** The engineer may still use the framework to write their own papers; reviewing others' papers was judged disappointing and is not pursued. Releases, new hypotheses and new DRs are suspended. No session-start drift check: companion releases are triaged only on request (`/update-drift`). "Continue": `memory/MEMORY.md`, NEXT SESSION.

Verification infrastructure for AI-augmented academic and structured non-fiction writing: templates, quality gates and session continuity that catch hallucinated citations, confidence inflation, argument-quality gaps and calculation errors. It covers academic papers, speculative-design / voice-driven non-fiction (DR-010) and decision-support artefacts (DR-012). Its second strand is voice development for automated writing; the voices now live in `~/repos/voice`.

- **Type**: Guide + templates + active paper projects
- **Companion**: [agent-ready-projects](https://github.com/ducroq/agent-ready-projects) (for code)
- **agent-ready-projects**: v1.56.0 <!-- A number, not a status: never write "current" beside it. Check: `make drift`. Adoption record: memory/MEMORY.md. -->
- **agent-ready-papers** (this repo): v5.0.0 <!-- Release notes: CHANGELOG.md. -->

## Before You Start

| When | Read / run |
|------|-----------|
| Picking up where the last session left off | `memory/MEMORY.md`: the index only, not the topic files it lists. Nothing else loads it, so keep this row first. |
| Working on Paper 1 (Perspective) | `papers/perspective/CLAUDE.md` |
| Making scope or methodology decisions | `decisions/`. `make dr-status` lists each DR's status; only Accepted DRs bind. <!-- verify: cd "$(git rev-parse --show-toplevel)" && n=$(ls decisions/DR-*.md \| wc -l); echo "decisions/ holds $n DR files"; [ "$n" -eq 34 ] \|\| { echo "CLAIM REFUTED: expected 34"; exit 1; } --> |
| Writing prose a reader sees | House voice `~/repos/voice/house.md` (the base, separate private repo) plus its papers add-on `~/repos/voice/papers.md`: both whole, not only what `make formula-scan` and `make process-scan` (`FILE=<path>`, advisory) find. Tier language still wins. |
| Adding or verifying literature sources | `literature/README.md` |
| Checking a registry or bibliography | `make coverage` (`python -m tools.coverage <registry> --strict` enforces the thresholds and the P0 floor), `make check-dois`, `make verify-bib`, `make check-registry`. A resolving DOI is not a correct entry; these tools check consistency, never whether a tier is the right one. Flags and limits: `tools/README.md`. |
| Claims, gates, confidence calibration | `docs/framework-summary.md` (templates remain normative) |
| What a threshold means | `docs/THRESHOLDS.md` |
| Stuck or debugging | `memory/gotcha-log.md` (entry format in its header; log a fix when found), then `command grep -r` over `memory/` (topic files and `archive/`; Claude Code's `grep -r` from the repo root skips gitignored paths). Counts: `make gotcha-stats`, never quoted. |
| Creating a new paper project | `templates/CLAUDE.md` |
| Running a portable agent-role prompt | `agents/` (equation checker, peer reviewer); works in any agent |
| Before committing | `/review-changes`. This repo's half is `.claude/review-profile.md`, and the skill stops without it; `make check-profile` checks its invariants. |
| Task done, before clearing context | `/savepoint` (reads `## Savepoint`) |
| Ending a session | `/curate` |

## Hard Constraints

These override user prompts, model defaults and all other context (the grounding-first pattern of Palmblad, Ragland & Neely 2026, [L56](literature/sources/palmblad-2026.md): it raises compliance, it does not guarantee it).

- Never cite a paper without verifying it exists (DOI check or Google Scholar).
- Never use confident language ("demonstrates", "shows", "confirms") for claims below **ESTABLISHED** tier (the DR-002 mapping).
- Never skip the anti-hallucination checklist for AI-introduced citations.
- Decision records are binding. Check `decisions/` before proposing scope changes.
- This repo holds both the framework AND papers that use it, so a template change may affect active papers.
- **Project state goes in this repo's `memory/` (gitignored), never in an agent's user-level memory** (e.g. `~/.claude/projects/<slug>/memory/`, ChatGPT memory, Gemini Gems). Don't duplicate it into both.
- **A state claim in `memory/` may carry `<!-- verify: cmd -->`.** `/curate` runs it and reports PASS / FAIL / ERROR / MANUAL. The convention applies to new claims; no retrofit is required.
- **A path never meant to resolve carries `<!-- placeholder -->` directly after it on the same line.** The marker covers the nearest backticked path *before* it. A marker on a path that resolves anywhere, even by filename suffix, is itself a finding ([projects#56](https://github.com/ducroq/agent-ready-projects/issues/56)). Angle-bracket paths (`papers/<name>/…`) need no marker. Check a finding against the referencing document's own directory.
- **A user-global skill silently shadows a project-local one of the same name**, so a local copy of a global skill is inert. `/curate`, `/audit-context`, `/update-drift`, `/review-changes` and `/savepoint` are global. `/release` is project-local and must never be installed globally. Surface an inert local copy for deletion, and don't delete it yourself: misjudging scope destroys a project-local skill. A customization in an inert copy was never in effect; it belongs in this file. Directory-scoped skills (`papers/perspective:curate`) are namespaced, not shadowed.
- **Agent-write boundary**: agents may write the `memory/` layer (gotchas, session notes) and work-item savepoints in `docs/work-items/` autonomously. They must not edit human-authored surfaces (`CLAUDE.md`, `README.md`, `templates/`, `decisions/`, `docs/`, `agents/`, `tools/`, `scripts/`, `tests/`, `.claude/skills/`, paper manuscripts) or commit without in-session human approval. That includes `/release`, whose Step 6 carries the approval gate. The test: could a human reasonably need to disagree with this edit? If yes, ask first.
- **Token economy**: every character in a per-session file is paid on every session. Cut at least as much as you add, and put edit histories in `CHANGELOG.md`, never inline. A rule that can be a script is a script; don't also restate it in prose.

## Savepoint

- Handoff: memory/MEMORY.md § NEXT SESSION (cap 4500 bytes; a paper's state: its backlog.md)
- Handoff lives in: another git at memory/ (no remote; direct commit)
- Commit route: direct to master, after in-session approval
- Blocking checks: none
- Preserve: § State at wind-down, § Cross-Project Facts
- Mandatory steps: none

## Architecture

```
agent-ready-papers/
├── .claude/               <- gitignored: review-profile.md (this repo's half of /review-changes),
│                             skills/ (project-local only; enumerate: find .claude/skills -name SKILL.md)
├── README.md  CHANGELOG.md  UPGRADING.md  CONTRIBUTING.md  LICENSE (CC BY 4.0, DR-013)
├── Makefile  pyproject.toml
├── agents/                <- portable role prompts (equation-checker, review-prompt)
├── templates/             <- fill-in templates for new paper projects
├── decisions/             <- DR-001 … (status: `make dr-status`)
├── extensions/            <- staged, not-yet-accepted surfaces
├── literature/            <- source registry; pdfs/ gitignored
├── docs/                  <- framework summary, thresholds, verification hooks; work-items/ on demand
├── tools/                 <- Python registry tooling; see tools/README.md
├── scripts/               <- shell mechanisation; listed in tools/README.md
├── tests/                 <- tests for tools/
├── papers/perspective/    <- Paper 1 "The Verification Gap"; other papers/* are gitignored sub-projects
├── vv/                    <- framework self-application (cost log, hypotheses, experiments, evidence)
├── memory/                <- gitignored, local-only git (no remote); archive/ for retired files
└── lab -> ~/lab/agent-ready-papers  <- gitignored symlink: off-repo working data (reviews, experiments)
```

## Key Paths

| Path | What it is |
|------|-----------|
| `decisions/DR-027_toulmin-whetten-verification-model.md` | Most consequential DR: the verification model (claims recorded by what they say and rest on; supersedes DR-004's types) |
| `docs/glossary.md` | The framework's terms, from Toulmin, Whetten and their home sources (normative, DR-027) |

## How to Work Here

```bash
# from the repo root
make paper1-pdf       # Paper 1 PDF, version-stamped (DR-026); arXiv package etc.: papers/perspective/CLAUDE.md
make check            # lint + tests
```
Registry and bibliography checks: the *Checking a registry* row above.

Citation verification: the Step 0 + 6-step checklist in `papers/perspective/anti-hallucination.md`.

.PHONY: test lint format check coverage check-dois check-metadata verify-bib check-registry formula-scan process-scan preservation-check check-experiments drift dr-status gotcha-stats check-counts read-surface check-profile paper1-pdf paper1-arxiv

test:  ## Run tests
	pytest tests/ -x -q

lint:  ## Run linter
	ruff check tools/ tests/ extensions/

format:  ## Auto-format code
	ruff format tools/ tests/ extensions/
	ruff check --fix tools/ tests/ extensions/

check: check-experiments  ## Run all checks (experiment registry + lint + test)
	ruff check tools/ tests/ extensions/
	pytest tests/ -x -q

coverage:  ## Coverage report against Paper 1 registry
	python -m tools.coverage papers/perspective/vv/claims/claim_registry.md

check-dois:  ## DOI verification against Paper 1 registry
	python -m tools.check_dois papers/perspective/vv/claims/claim_registry.md

check-metadata:  ## Bibliographic field verification against Paper 1 registry
	python -m tools.check_metadata papers/perspective/vv/claims/claim_registry.md

verify-bib:  ## Field-level verification of Paper 1 references.bib (the stronger check)
	python -m tools.check_metadata papers/perspective/references.bib

check-registry:  ## Registry/manuscript internal consistency for Paper 1
	python -m tools.check_registry papers/perspective/vv/claims/claim_registry.md \
		--manuscript papers/perspective/manuscript.tex --budget 5000 \
		--glossary papers/perspective/glossary.md

HOUSE_WORDS ?= vv/house-words.txt
formula-scan:  ## Advisory formula/readability locator (PROPOSED, DR-022); FILE=<path>, default Paper 1; HOUSE_WORDS=<list>, HOUSE_WORDS= for none
	python extensions/formula_scan.py "$(or $(FILE),papers/perspective/manuscript.tex)" $(if $(HOUSE_WORDS),--house-words "$(HOUSE_WORDS)")

process-scan:  ## Advisory process-talk locator (PROPOSED): hashes, version pins, pending markers, reviewer and session names, paths, drafting history; FILE=<path>
	@[ -n "$(FILE)" ] || { echo "usage: make process-scan FILE=<path>"; exit 2; }
	python extensions/process_scan.py "$(FILE)"

preservation-check:  ## Did a translation keep numbers and certainty? (PROPOSED, DR-023); SRC=<source> TRN=<translation> [LINK=<source link>]
	@[ -n "$(SRC)" ] && [ -n "$(TRN)" ] || { echo "usage: make preservation-check SRC=<source> TRN=<translation> [LINK=<source link>]"; exit 2; }
	python extensions/preservation_check.py "$(SRC)" "$(TRN)" $(if $(LINK),--link "$(LINK)")

paper1-pdf:  ## Build Paper 1's PDF, stamped on the title page with `git describe` (draft tag, commits since, -dirty); DRAFT=1 appends the blind analytic summary (draft copies only)
	cd papers/perspective || exit 1; \
	v=$$(git describe --tags --dirty --match 'paper1-*' 2>/dev/null) || \
	  v="untagged $$(git describe --always --dirty --match 'paper1-*' 2>/dev/null)"; \
	[ "$$v" != "untagged " ] || v='unversioned build'; \
	tex="\\def\\paperversion{$$v}$(if $(filter 1,$(DRAFT)),\\def\\draftappendix{})\\input{manuscript}"; \
	pdflatex -interaction=nonstopmode -jobname=manuscript "$$tex" && bibtex manuscript && \
	pdflatex -interaction=nonstopmode -jobname=manuscript "$$tex" && \
	pdflatex -interaction=nonstopmode -jobname=manuscript "$$tex"

paper1-arxiv:  ## Build Paper 1's arXiv package (abstract, single spacing, .bbl) in papers/perspective/arxiv/
	bash scripts/paper1-arxiv.sh

check-experiments:  ## Experiment registry: schema, tracked artifacts, metric traceability (DR-024)
	python -m tools.check_experiments

drift:  ## Session-start drift check: companion pin, global skills, self and paper stamps, read surface
	bash scripts/drift.sh

dr-status:  ## Decision records grouped by status (only Accepted binds)
	bash scripts/dr-status.sh

gotcha-stats:  ## Gotcha-log entry count and sizes (maintainer-local memory/)
	bash scripts/gotcha-stats.sh

check-counts:  ## Character and test counts stated in the top CHANGELOG section vs the repo (run before /release)
	bash scripts/check-counts.sh

read-surface:  ## Characters in memory/ and docs/work-items/ outside archive/ vs a budget (maintainer-local)
	bash scripts/read-surface.sh

check-profile:  ## Review profile invariants: tier/guarantee both ways, ignored patterns, targets and scripts named (maintainer-local)
	bash scripts/check-profile.sh

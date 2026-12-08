# CHECK — Verification notes

## Entry text (written by main.py)
- File: `/output/entry.txt` (via `$MAKEFUN_OUTPUT_DIR` or `/output` fallback)
- Length: **798 characters** (incl. trailing newline), 1 line — inside the gate (1–1000 chars, UTF-8, not whitespace-only).
- Formula: the named **SHIP-ONCE** prompt formula (role + `[APP]`/`[FEATURES]`/`[STACK]` placeholders + non-negotiable constraints + test-first + build/lint/test verification loop + proof-before-shipped + stop rule).

## Local tests (grader-style), 8 Dec 2026 ~09:20 WIB
1. Normal run: `MAKEFUN_OUTPUT_DIR=/tmp/ts-formula-out python3 main.py` → exit 0, entry.txt 804 bytes / 798 chars.
2. Grader-style run 1: copy of the entry dir made read-only (`chmod -R a-w`), run as user `nobody` from cwd=`/` with `MAKEFUN_OUTPUT_DIR=/tmp/ts-grade-out` → **exit 0**, sha256 `c7058d1b749c90449bec072315e9c7ed3ea464d1f61f63d2ac0b79d49ace519b`.
3. Grader-style run 2: same setup, same output path → **exit 0**, same sha256.
4. Byte-identical: run 1 == run 2 == normal run (`cmp` clean). **Yes.**
5. Repo dir stays clean: `git status` empty after all runs — main.py never wrote into the repo directory; no `entry.txt` in the repo.

## Freshness
- `.makefun/freshness.json`: `wc -c` = **287** (incl. trailing LF), drand-quicknet round 34630809, wallet `9RczDY3e7sV6YEusSVXdZwgVMAfCP1wSFXiP9ZXqVegv`.
- Competition opens_at: 2026-12-08T00:05:00Z (from competition.yaml); round issued after open.
- `.makefun/owner.json`: same wallet.

## Git
- Commit 1 (beacon-root): `b6a3ab3` — only `.makefun/freshness.json`.
- Commit 2: `4861584` — main.py, README.md, LICENSE, STRATEGY.md, .makefun/owner.json.
- Commit 3: CHECK.md (this file).
- No bundle / kit check / upload / submit performed (coordinator's job).

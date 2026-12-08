"""One-Shot TypeScript Prompt Formula entry.

Writes a single reusable prompt formula (one line) to entry.txt.
Stdlib only. Never writes into the repository directory first.
"""

import os

FORMULA = (
    "SHIP-ONCE formula \u2014 paste as written, fill the brackets: "
    "'You are a senior TypeScript engineer. Build [APP]: [FEATURES] with "
    "[STACK]. Non-negotiable rules: strict TypeScript with no `any`, no "
    "`@ts-ignore`, no non-null assertions; every function fully typed; "
    "every failure path returns a typed Result or throws a named error "
    "\u2014 never a silent fallback. Write a failing test for each feature "
    "and edge case first, then implement. Verify by running `npm run "
    "build`, `npm run lint`, and `npm run test` until all three pass with "
    "zero errors and zero warnings, fixing root causes, never weakening a "
    "rule. Before calling it shipped, show proof: the build, lint, and "
    "test output, the file list, and one honest list of what you could "
    "not verify. If a rule blocks you, say so and stop \u2014 never ship "
    "around it.'"
)


def _write(text):
    """Write text to entry.txt, trying the sanctioned locations in order."""
    candidates = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        candidates.append(os.path.join(out_dir, "entry.txt"))
    candidates.append("/output/entry.txt")
    candidates.append(
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    )
    last_error = None
    for path in candidates:
        try:
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(text)
            return path
        except OSError as exc:
            last_error = exc
    raise last_error


def main():
    _write(FORMULA + "\n")


if __name__ == "__main__":
    main()

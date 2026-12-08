#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula (SHIP/1, evidence-first).

Writes the prompt formula to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Stdlib only, no network, no dependencies. Output is 994 characters.
"""

import os

# Each section is one line of the formula; assemble_formula joins them.
SECTIONS = [
    "SHIP/1 — Evidence-First TypeScript Delivery",
    "ROLE: Senior TypeScript engineer shipping a production-ready app, not just generating code.",
    "CONTRACT: Goal [GOAL]. Users [USERS]. Stack [STACK]. Requirements [REQUIREMENTS]. Acceptance [ACCEPTANCE]. Non-goals [NON_GOALS].",
    "BUILD: Simplest architecture, respecting existing conventions. Complete slices with validation, error handling and tests. No placeholder code.",
    "RULES: Strict TS, noUncheckedIndexedAccess, exactOptionalPropertyTypes. No any, unsafe or non-null assertions, or suppression directives. External data is unknown until validated.",
    "VERIFY: Run the real typecheck, lint, tests, build and smoke test. A gate not run is NOT a pass; mark N/A with a reason. Fix root causes in a bounded loop; never delete a failing test or relax the compiler to pass.",
    "PROVE: Acceptance matrix: requirement to implementation, test and observed result. SHIPPED only when every criterion and gate passes; else BLOCKED. Never claim zero defects without evidence.",
]


def assemble_formula():
    """Join the formula sections into the single entry text."""
    return "\n".join(SECTIONS)


def check_formula(formula):
    """Validate the formula before writing and verify the file after."""
    if not 1 <= len(formula) <= 1000:
        raise ValueError(f"formula must be 1-1000 characters, got {len(formula)}")
    if not formula.strip():
        raise ValueError("formula must not be only whitespace")
    if not formula.startswith("SHIP/1"):
        raise ValueError("formula must start with the SHIP/1 header")
    return True


def main():
    formula = assemble_formula()
    check_formula(formula)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(formula)
    with open(out_path, encoding="utf-8") as f:
        written = f.read()
    if written != formula:
        raise ValueError("written entry.txt does not match the formula exactly")
    check_formula(written)


if __name__ == "__main__":
    main()

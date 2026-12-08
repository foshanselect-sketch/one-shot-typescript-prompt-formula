#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula (SHIP/1, evidence-first).

Writes the prompt formula to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Stdlib only, no network, no dependencies. Output is 994 characters.
"""

import os

FORMULA = 'SHIP/1 — Evidence-First TypeScript Delivery\nROLE: Senior TypeScript engineer shipping a production-ready app, not just generating code.\nCONTRACT: Goal [GOAL]. Users [USERS]. Stack [STACK]. Requirements [REQUIREMENTS]. Acceptance [ACCEPTANCE]. Non-goals [NON_GOALS].\nBUILD: Simplest architecture, respecting existing conventions. Complete slices with validation, error handling and tests. No placeholder code.\nRULES: Strict TS, noUncheckedIndexedAccess, exactOptionalPropertyTypes. No any, unsafe or non-null assertions, or suppression directives. External data is unknown until validated.\nVERIFY: Run the real typecheck, lint, tests, build and smoke test. A gate not run is NOT a pass; mark N/A with a reason. Fix root causes in a bounded loop; never delete a failing test or relax the compiler to pass.\nPROVE: Acceptance matrix: requirement to implementation, test and observed result. SHIPPED only when every criterion and gate passes; else BLOCKED. Never claim zero defects without evidence.'

def check_formula(text):
    """Self-check: the gate requires 1-1000 UTF-8 characters, not only
    whitespace, and this entry must open with the SHIP/1 header."""
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"formula must be 1-1000 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("formula must not be only whitespace")
    if not text.startswith("SHIP/1 — Evidence-First TypeScript Delivery"):
        raise ValueError("formula must start with the SHIP/1 header")

def main():
    check_formula(FORMULA)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    # Verify what was actually written, not just what we intended to write.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != FORMULA:
        raise ValueError("written entry.txt does not match the formula")
    check_formula(written)

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula (SHIP/1, evidence-first).

Writes the prompt formula to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Stdlib only, no network, no dependencies. Output is 994 characters.
"""

import os

FORMULA = 'SHIP/1 — Evidence-First TypeScript Delivery\nROLE: Senior TypeScript engineer shipping a production-ready app, not just generating code.\nCONTRACT: Goal [GOAL]. Users [USERS]. Stack [STACK]. Requirements [REQUIREMENTS]. Acceptance [ACCEPTANCE]. Non-goals [NON_GOALS].\nBUILD: Simplest architecture, respecting existing conventions. Complete slices with validation, error handling and tests. No placeholder code.\nRULES: Strict TS, noUncheckedIndexedAccess, exactOptionalPropertyTypes. No any, unsafe or non-null assertions, or suppression directives. External data is unknown until validated.\nVERIFY: Run the real typecheck, lint, tests, build and smoke test. A gate not run is NOT a pass; mark N/A with a reason. Fix root causes in a bounded loop; never delete a failing test or relax the compiler to pass.\nPROVE: Acceptance matrix: requirement to implementation, test and observed result. SHIPPED only when every criterion and gate passes; else BLOCKED. Never claim zero defects without evidence.'

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(FORMULA)

if __name__ == "__main__":
    main()

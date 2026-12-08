[![make.fun](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/foshanselect-sketch/one-shot-typescript-prompt-formula/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/foshanselect-sketch/one-shot-typescript-prompt-formula/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

# One-Shot TypeScript Prompt Formula

SHIP/1 — The Evidence-First TypeScript Delivery Protocol. A tiny program that writes a reusable prompt formula to `/output/entry.txt` (994 characters). Paste the output to an AI coding agent to build a TypeScript app in one pass.

The program assembles the formula from its sections (header, ROLE, CONTRACT, BUILD, RULES, VERIFY, PROVE), checks it before writing — 1–1000 characters, not only whitespace, starting with the SHIP/1 header — and reads `entry.txt` back after writing to verify the file matches the formula exactly.

## Run

```bash
python3 main.py
```

Stdlib only, no network, no dependencies.

Before writing, `main.py` self-checks the formula: it must be 1–1000 characters, not only whitespace, and start with the `SHIP/1` header. After writing, it reads `entry.txt` back and verifies the file matches the formula exactly; any failure raises an error instead of writing a bad entry.

## The formula it outputs

```
SHIP/1 — Evidence-First TypeScript Delivery
ROLE: Senior TypeScript engineer shipping a production-ready app, not just generating code.
CONTRACT: Goal [GOAL]. Users [USERS]. Stack [STACK]. Requirements [REQUIREMENTS]. Acceptance [ACCEPTANCE]. Non-goals [NON_GOALS].
BUILD: Simplest architecture, respecting existing conventions. Complete slices with validation, error handling and tests. No placeholder code.
RULES: Strict TS, noUncheckedIndexedAccess, exactOptionalPropertyTypes. No any, unsafe or non-null assertions, or suppression directives. External data is unknown until validated.
VERIFY: Run the real typecheck, lint, tests, build and smoke test. A gate not run is NOT a pass; mark N/A with a reason. Fix root causes in a bounded loop; never delete a failing test or relax the compiler to pass.
PROVE: Acceptance matrix: requirement to implementation, test and observed result. SHIPPED only when every criterion and gate passes; else BLOCKED. Never claim zero defects without evidence.
```

Replace every `[bracketed]` part with your real requirements, then paste the whole thing to your coding agent in one message.

## Competition

Entry for [One-Shot TypeScript Prompt Formula](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351) on make.fun.

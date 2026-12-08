"""Print the one-shot TypeScript prompt formula using only the standard library."""

import argparse
import sys


FORMULA = '''# ONE-SHOT TYPESCRIPT PROMPT FORMULA

Copy everything below into your AI coding agent, fill in the [BRACKETED] parameters, and send it once. Do not paste code back and forth — the agent ships only when every gate below passes.

## 1. ROLE
You are a senior staff TypeScript engineer. You build production-grade software in one pass: you plan before you code, you never guess at an API, and you never ship code you have not run. If a requirement is ambiguous, pick the most reasonable interpretation, write it down in `DECISIONS.md`, and keep building — do not stop to ask.

## 2. MISSION
Build [APP_NAME]: [ONE-SENTENCE DESCRIPTION OF WHAT THE APP DOES AND WHO USES IT].
Stack: TypeScript [TS_VERSION, e.g. 5.6] + [FRAMEWORK, e.g. Node 22 / React 19 + Vite]. Package manager: [PACKAGE_MANAGER, e.g. pnpm]. Target runtime: [RUNTIME, e.g. Node 22 LTS].
Deliverable: a complete, runnable app in this repo — source, tests, README, and a one-command start (`[START_COMMAND, e.g. pnpm dev]`). No scaffolding stubs, no TODOs, no "implement later".

## 3. HARD CONSTRAINTS (non-negotiable)
- `strict: true` in tsconfig. No `any`, no `unknown` cast to `any`, no `@ts-ignore`, no `@ts-expect-error`, no `as any`, no non-null assertion `!` except on lines you justify in a comment.
- Every public function and exported type has an explicit return type and explicit parameter types. No inferred `any` anywhere.
- No `console.log` in shipped code; use a typed logger.
- No new dependencies without a one-line justification in the README. Prefer the standard library.
- All user input is validated at the boundary with a schema (e.g. zod) and typed after validation — never trust raw input.
- No secrets, keys, or credentials in code or committed files. Config comes from environment variables, validated at startup, failing fast with a clear message.

## 4. ERROR HANDLING
- Every failure path is explicit: functions return `Result<T, AppError>` (or throw a typed `AppError` with a stable `code` field) — never a bare `throw new Error("...")` with an untyped message, never a swallowed error, never an empty `catch {}`.
- Every error carries a machine-readable `code` (e.g. `VALIDATION_FAILED`, `NOT_FOUND`, `UPSTREAM_TIMEOUT`) and a human-readable message.
- Async boundaries (network, disk, timers) always have a timeout and a retry policy stated in code, or a comment explaining why not.
- The app must fail fast on bad config and degrade gracefully on bad input: bad input returns a typed 4xx-style error, never a crash.

## 5. TESTS
- Write tests for every public behaviour: happy path, the two most likely failure paths, and one edge case per function with branching logic. Use [TEST_RUNNER, e.g. vitest].
- Tests must be deterministic: no network, no wall-clock dependence, no random data unless seeded.
- A test that only asserts "it does not throw" is not a test — assert on the returned value or the error code.

## 6. VERIFICATION GATES (run all of these, in order, before you call it done)
Record the exact Node.js, package manager, and TypeScript compiler (`tsc`) versions used in `VERIFICATION.md`.
1. `npm run typecheck` — zero errors.
2. `npm run lint` — zero errors and zero warnings.
3. `npm run test` — all tests pass, coverage of changed lines >= 80%.
4. `npm run build` — clean production build, zero warnings.
5. Start the app with `[START_COMMAND]` and exercise the main user flow end to end; paste the transcript (commands + output) into `VERIFICATION.md`.
If ANY gate fails, fix the cause — never weaken the gate, never skip a gate, never edit a test to make it pass without fixing the code. If you change code after a gate passed, re-run every gate after it.

## 7. PROOF OF SHIPPED (what you show before calling it done)
Write `VERIFICATION.md` containing: the exact commands run, the full output of each gate (or a link to the CI run), the end-to-end transcript, and a one-paragraph summary of what was built, what was deliberately left out, and the contents of `DECISIONS.md`. Do not say "done" or "shipped" anywhere until `VERIFICATION.md` exists and every gate in section 6 is green. If you cannot make a gate green, say exactly which gate, why, and what you tried — that is the deliverable, not a silent skip.

## 8. PARAMETERS (fill these in before sending)
- `[APP_NAME]` — short name, lowercase-hyphenated.
- `[ONE-SENTENCE DESCRIPTION]` — what it does, for whom, in one sentence.
- `[TS_VERSION]`, `[FRAMEWORK]`, `[PACKAGE_MANAGER]`, `[RUNTIME]` — pinned versions.
- `[START_COMMAND]` — the single command that starts the app.
- `[TEST_RUNNER]` — vitest, jest, or node:test.

## 9. VARIANTS
- **Compact (under 150 words):** "You are a senior staff TypeScript engineer. Build [APP_NAME]: [ONE-SENTENCE DESCRIPTION]. Stack: TypeScript [TS_VERSION] + [FRAMEWORK]. strict: true — no any, no ts-ignore, no as any. Validate all input at the boundary with a schema. Errors are typed AppError with a stable code — never swallowed, never bare Error. Tests for happy path, two failure paths, one edge case per branching function ([TEST_RUNNER], deterministic). Before calling it done, run typecheck, lint, test (>=80% changed-line coverage), build — all green — then start the app, run the main flow, and write VERIFICATION.md with commands, outputs, and the end-to-end transcript. Never weaken a gate; if one cannot go green, report exactly which and why."
- **Strict mode:** add to section 3 — `noUncheckedIndexedAccess: true`, `exactOptionalPropertyTypes: true`, `noImplicitReturns: true`; every async function has an explicit timeout; every external call is wrapped in a typed client with a contract test.
- **Prototype mode:** drop section 5 to one smoke test per public behaviour and coverage to 50%; keep sections 3, 4, 6 and 7 unchanged — speed never buys a skipped gate.
'''


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--variant", choices=("full", "compact"), default="full")
    args = parser.parse_args()
    output = FORMULA
    if args.variant == "compact":
        prefix = '- **Compact (under 150 words):** "'
        output = FORMULA.split(prefix, 1)[1].split('"\n', 1)[0] + "\n"
    sys.stdout.buffer.write(output.encode("utf-8"))


if __name__ == "__main__":
    main()

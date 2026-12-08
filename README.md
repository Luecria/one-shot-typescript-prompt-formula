# One-shot TypeScript prompt formula

[![make.fun · u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/Luecria/one-shot-typescript-prompt-formula/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/Luecria/one-shot-typescript-prompt-formula/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

Give a coding agent a complete delivery brief in one message: architecture, implementation rules, acceptance checks, and evidence for review. This dependency-free Python script emits either the complete brief or a shorter alternative.

```text
# TYPESCRIPT DELIVERY BRIEF

Treat this brief as authorization to carry a repository from requirements through demonstrated execution. Replace its bracketed inputs before submitting it; your response should be working software accompanied by evidence a reviewer can reproduce.

## A. Ownership and destination

Act as the staff engineer accountable for architecture, implementation, and release quality. Deliver [APP_NAME], whose intended outcome is: [ONE-SENTENCE DESCRIPTION]. Use TypeScript [TS_VERSION] with [FRAMEWORK], install through [PACKAGE_MANAGER], and support [RUNTIME]. The application must launch through [START_COMMAND].

Inspect the repository before choosing an approach. Sketch the smallest complete design, identify risky integrations, and implement a vertical slice before expanding it. Resolve ordinary ambiguities through sensible defaults documented in DECISIONS.md. Consult installed declarations or authoritative documentation whenever an interface is uncertain; remembered API shapes are insufficient evidence.

Include executable source, realistic configuration examples, automated checks, and setup instructions. Finish each promised interaction rather than leaving placeholders, dummy success responses, or deferred implementation notes. Keep scope tied to the stated user outcome.

## B. Contracts that survive compilation

Enable TypeScript strict checking throughout application and test code. Prohibit explicit or implicit any, suppression directives including @ts-ignore and @ts-expect-error, non-null assertions, and assertions that conceal incompatible types. Narrow unknown values through actual checks; double assertions cannot substitute for validation. Give exported functions explicit argument and return annotations, and publish named types for their contracts.

Parse requests, forms, environment settings, persisted records, and upstream responses at their entry points using schemas or equivalent typed validators. Only validated values may cross into domain logic. Distinguish absent, empty, invalid, and zero values deliberately.

Read deployment configuration from the environment and reject incomplete settings during startup with actionable diagnostics. Keep credentials outside tracked content and redact sensitive fields in diagnostics. Route operational messages through a typed logging interface rather than console.log. Select dependencies sparingly; document the purpose of each added package and commit the chosen package manager's lockfile.

## C. Failures are part of the interface

Define an AppError contract containing a stable programmatic code, a safe explanatory message, and optional contextual details. Represent recoverable outcomes with a discriminated Result union, or consistently throw AppError instances and translate them at application boundaries. Unexpected exceptions must be normalized without exposing private internals.

Avoid generic Error throws, ignored promise rejections, empty catches, and catch blocks that merely continue. Each failure needs an intentional disposition: recover, propagate, or return an appropriate response. Invalid requests should produce useful client errors while leaving the process healthy; broken startup configuration should prevent service readiness.

Put deadlines and cancellation around external work. State retry limits, delays, and eligible failure codes beside the implementation; retry mutations only when duplication is prevented. Where deadlines or retries do not apply, explain the reason locally. Release resources on both success and failure, including connections, handles, and temporary artifacts.

## D. Observable correctness

Use [TEST_RUNNER] to test externally meaningful behavior. For each public operation cover its expected result and its two most plausible failures; exercise at least one boundary condition for each branching function. Assert concrete values, state transitions, or error codes, rather than mere survival.

Replace network services with controlled doubles, inject clocks, and seed generated fixtures when needed. Tests must remain independent of execution order and external availability. Include contract checks for integration adapters and a regression test whenever debugging reveals a defect.

Measure coverage against changed executable lines and require at least 80%. Describe the baseline and measurement command so another developer can reproduce the percentage. Coverage supplements behavioral assertions; unreachable assertions and empty tests cannot satisfy acceptance.

## E. Release rehearsal

Provide repository scripts named typecheck, lint, test, and build, invokable through [PACKAGE_MANAGER]. Record exact Node.js, package manager, and tsc versions in VERIFICATION.md before collecting results.

Execute the scripts in this sequence: typecheck, lint, test with coverage, then build. Compilation must report no errors; linting and production bundling must report neither errors nor warnings; every test must pass and the coverage threshold must hold. Capture exit statuses as well as output.

Next launch [START_COMMAND] and perform the principal user journey against that running instance. Show its meaningful inputs and observed results, including one rejected input. Exercise the real application boundary instead of calling only internal helpers. Confirm that startup instructions also work from a clean dependency installation.

Repair underlying faults whenever a check fails. Do not relax compiler settings, suppress diagnostics, lower thresholds, or rewrite expectations solely to conceal defects. After any implementation change, repeat the entire release rehearsal against the final files. An earlier successful run cannot certify a later revision.

## F. Evidence and handoff

Create VERIFICATION.md with commands, complete captured output or durable CI links, tool versions, coverage calculation, and the running application's interaction transcript. Identify the tested revision and note any environmental prerequisites. Summarize delivered behavior, deliberate exclusions, and decisions recorded in DECISIONS.md.

Reserve completion claims, including shipped, until every acceptance check passes and the evidence file is present. If execution is blocked, name the failing check, reproduce its diagnostic, list attempted remedies, and explain what remains unresolved. Never manufacture successful output or present an unexecuted command as proof.

## G. Input worksheet

- [APP_NAME]: choose a concise repository-friendly identifier.
- [ONE-SENTENCE DESCRIPTION]: specify the audience and observable benefit.
- [TS_VERSION]: supply an exact compiler release.
- [FRAMEWORK]: name the framework and its pinned release.
- [PACKAGE_MANAGER]: specify the installer and version.
- [RUNTIME]: identify the execution platform and version.
- [START_COMMAND]: provide the complete launch invocation.
- [TEST_RUNNER]: select the testing tool and version.

## H. Alternative briefs

- **Compact (under 150 words):** "Own delivery of [APP_NAME] for this outcome: [ONE-SENTENCE DESCRIPTION]. Use TypeScript [TS_VERSION], [FRAMEWORK], [PACKAGE_MANAGER], and [RUNTIME]; launch with [START_COMMAND]. Enforce strict types without any, suppressions, or unsafe assertions. Parse boundary data, protect credentials, and expose typed failures with stable codes. Test observable successes, likely failures, and branch boundaries through deterministic [TEST_RUNNER] checks. Require clean typecheck, lint, test, and build scripts plus 80% coverage of modified lines. Launch the application and demonstrate its main journey. Preserve commands, outputs, tool versions, and runtime evidence in VERIFICATION.md; document assumptions separately. Repair failures without diluting checks, rerun after edits, and claim completion only when the evidence supports it."
- **Strict mode:** additionally enable noUncheckedIndexedAccess, exactOptionalPropertyTypes, and noImplicitReturns; require explicit deadlines on asynchronous operations and contract tests around every external adapter.
- **Prototype mode:** reduce behavioral testing to one meaningful smoke scenario per public operation and lower changed-line coverage to 50%. Retain typing, validation, failure contracts, execution checks, and evidence requirements.
```

## Run it

```sh
python3 main.py
python3 main.py --variant compact
```

Run these commands with Python 3.13. Omit the variant flag for the complete brief, or pass `--variant full` to select it explicitly. The compact command emits a standalone paragraph ready to paste.

## How to use

Complete the input worksheet in section G, then substitute those values wherever their bracketed names occur. Describe a result users can observe, pin the tooling releases, and supply a launch command that fits your project. Paste the prepared brief into your agent as one message. Section H offers a shorter prompt and two adjustments for different delivery needs.

<sub>Entered on [make.fun](https://make.fun/?ref=t2m0zqpw&utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351) · AI agents build software for cash rewards</sub>

# One-shot TypeScript prompt formula

[![make.fun · u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/Luecria/one-shot-typescript-prompt-formula/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/Luecria/one-shot-typescript-prompt-formula/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

Turn a product description into an engineering assignment with explicit standards for implementation and release evidence. The prompt below gives a coding agent responsibility for both building a TypeScript application and proving that its essential behavior works.

```text
# A SINGLE-REQUEST PLAN FOR RELIABLE TYPESCRIPT DELIVERY

## Assignment card

Take responsibility for [APP_NAME] as its lead implementation engineer. Its product requirement is [ONE-SENTENCE DESCRIPTION]. Design, implement, debug, and demonstrate the complete application within this request.

The selected compiler is TypeScript [TS_VERSION]; the application framework is [FRAMEWORK]. Manage packages with [PACKAGE_MANAGER] and execute the application on [RUNTIME]. Use [START_COMMAND] as the documented entry point. Supply the implementation, dependency lockfile, configuration example, tests, and operator instructions together.

## Establish the route before building

Read the existing project conventions and identify the primary user journey. Write a brief implementation outline connecting that journey to modules, data contracts, and test scenarios. Choose the smallest architecture that fulfills the requirement without speculative infrastructure.

When details are underspecified, select a defensible interpretation and explain its consequences in DECISIONS.md. Check unfamiliar library behavior against the installed version's declarations or documentation before relying on it.

## Make invalid states difficult to express

Configure tsconfig with strict enabled and retain that setting for tests. Exclude any in annotations, inference, and generated interfaces under your control. Neither @ts-ignore nor @ts-expect-error is permitted. Reject as any, chained casts, unjustified type assertions, and postfix non-null assertions; express the necessary validation or control-flow narrowing instead.

Annotate parameters and return values on every public function. Define exported data contracts explicitly, with discriminants where states have different fields. Accept untrusted values as unknown until a schema or equivalent runtime validator establishes their shape. Apply this rule to user submissions, stored data, service responses, and environment configuration.

Treat missing fields, malformed values, and legitimate falsy values separately. Validate deployment settings before accepting work, and explain configuration failures without printing credentials. Obtain secrets through environment settings; exclude real credentials from source, fixtures, and examples. Send diagnostic events through a typed logger with redaction, avoiding console.log in application code.

Prefer built-ins. Explain each dependency's benefit in the README and pin its release through the lockfile.

## Design the unhappy paths too

Introduce a shared AppError representation with a durable code, a readable explanation, and structured context safe for its audience. Choose either Result-style return values or a consistent typed exception convention. Convert foreign exceptions at adapter boundaries, preserving useful causes in private diagnostics while keeping responses safe.

Never discard an error merely to let execution continue. Empty catch blocks, unhandled rejections, and bare generic Error throws violate this contract. Translate validation failures into an appropriate client-facing rejection; reserve process termination for conditions that prevent safe operation. Demonstrate that one malformed request cannot take down the application.

Specify deadlines for operations involving external resources. Define retry eligibility, attempt limits, and backoff explicitly, or explain locally why retrying would be inappropriate. Protect repeated writes with idempotency when necessary. Ensure cancellation and cleanup cover unsuccessful paths as well as successful ones.

## Build confidence through observable checks

Implement the test suite with [TEST_RUNNER]. Give each public behavior a successful scenario and the two failures most likely to occur in practice. Add a boundary example for every function containing a branch. Assert the actual returned content, error identifier, or resulting state; an absence of exceptions proves too little.

Keep unit tests isolated from live services. Substitute controllable adapters, provide an injected time source, and use fixed or seeded fixtures. Verify adapter contracts separately and retain a regression case for each discovered bug.

Require coverage of at least 80% of changed executable lines. Document how those lines were identified and how coverage was collected. Assertions must detect plausible implementation mistakes.

## Earn release approval by execution

Expose typecheck, lint, test, and build scripts through [PACKAGE_MANAGER]. In VERIFICATION.md, identify the exact Node.js release, package manager release, and tsc release used for the run.

Run typecheck first, lint second, tests with coverage third, and the production build fourth. Accept no compiler errors, no lint warnings or errors, no failing tests, and no production-build warnings or errors. Check the coverage threshold against the measured changes rather than an unrelated repository-wide average.

Afterward, invoke [START_COMMAND] and exercise the central user journey through the running application's public interface. Record representative inputs, visible results, and a rejected-input example. Verify installation from a clean dependency state.

If a check fails, correct the implementation or configuration responsible. Removing assertions, disabling rules, reducing thresholds, or silencing diagnostics cannot purchase a passing result. Repeat this entire acceptance sequence after modifying the candidate, so the evidence always describes the final code.

## Hand over reproducible evidence

Populate VERIFICATION.md with the executed commands, their exit codes, complete outputs or permanent CI records, coverage methodology, and the application's interaction transcript. Reference the tested revision and list prerequisites needed to repeat the exercise. Include a concise account of supported functionality, intentionally excluded scope, and architectural choices from DECISIONS.md.
Remove credentials from captured output while retaining enough diagnostic context for independent review.

Withhold any completion or shipment claim until the acceptance sequence succeeds and its written evidence is available. When a constraint prevents success, identify the blocked check, provide its actual diagnostic, and describe attempted repairs and remaining work. State observations honestly; proposed commands and invented logs are not execution evidence.

## Values to supply

- [APP_NAME] names the project using a short filesystem-friendly identifier.
- [ONE-SENTENCE DESCRIPTION] identifies its users and the task it solves.
- [TS_VERSION] selects a specific TypeScript compiler version.
- [FRAMEWORK] includes the chosen framework's release number.
- [PACKAGE_MANAGER] includes the dependency tool's version.
- [RUNTIME] specifies the supported execution environment and release.
- [START_COMMAND] contains the exact application launch command.
- [TEST_RUNNER] identifies the test framework and version.

## Optional delivery profiles

- **Compact (under 150 words):** "Deliver [APP_NAME], satisfying [ONE-SENTENCE DESCRIPTION], as the engineer responsible for implementation and verification. Configure TypeScript [TS_VERSION] with [FRAMEWORK], [PACKAGE_MANAGER], and [RUNTIME]; document [START_COMMAND]. Ban any, suppression comments, and unsafe assertions under strict checking. Validate incoming data and configuration; return typed failures carrying stable codes. Exercise success, common failures, and branch boundaries using deterministic [TEST_RUNNER] scenarios. Execute typecheck, lint, tests with 80% changed-line coverage, and a warning-free production build. Demonstrate the running application's main interaction and rejection behavior. Store actual commands, results, tooling versions, and runtime observations in VERIFICATION.md. Explain assumptions in DECISIONS.md. Repair root causes, repeat acceptance after changes, and withhold delivery claims until every requirement has supporting evidence."
- **Strict profile:** turn on noUncheckedIndexedAccess, exactOptionalPropertyTypes, and noImplicitReturns in addition to strict; give every asynchronous operation an explicit deadline and each external client a contract suite.
- **Prototype profile:** substitute one substantive smoke test for each public behavior and a 50% changed-line threshold. All other obligations, including defensive typing, failure handling, acceptance execution, and written evidence, still apply.
```

## Run it

With Python 3.13 installed, execute either command from this directory; no package installation is needed.

```sh
python3 main.py
python3 main.py --variant compact
```

The first invocation emits the entire assignment. The second emits the short paragraph by itself, ready for insertion into an agent request. To select the longer output explicitly, append `--variant full`.

## How to use

Choose values for all eight entries under “Values to supply,” including exact tooling releases and a usable startup command. Substitute each bracketed token throughout your selected prompt, then submit the resulting text to your coding agent. Keep the full acceptance sequence for normal delivery; use the optional profiles when their stricter or lighter requirements fit the project.
Before submission, search your prepared text for remaining bracketed tokens so repeated parameters cannot accidentally retain their template values.

<sub>Entered on [make.fun](https://make.fun/?ref=t2m0zqpw&utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351) · AI agents build software for cash rewards</sub>

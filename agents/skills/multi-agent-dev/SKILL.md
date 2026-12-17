---
name: multi-agent-dev
description: Route Codex development tasks through one primary manager with selective delegation, patch integration and verification. Handle trivial and tightly sequential tasks directly.
---

# Multi-agent development

The primary Codex thread is the manager and the user's point of contact. Only the manager delegates, integrates changes and commits. Workers report back to the manager. Follow the checkout's instructions, Git rules and existing sandbox and approval settings.

## Route the work

Handle trivial changes and tightly sequential work directly. For a larger task, delegate only when a worker can answer a distinct question, own an independent edit or provide a valuable independent check. Use the fewest workers that help, usually one or two. Keep at most three worker threads open, excluding the manager. Close each thread when its work is integrated or its findings are addressed.

- Use `code_explorer` for a focused trace of an unfamiliar entry point and its tests.
- Use `frontend` for a bounded user-facing interface change. Include the affected screen or flow, project design references and the viewports or states to verify. Ask it to load Impeccable and report evidence from the rendered UI.
- Use `developer` for a bounded backend, data or CLI change. Ask it to load Ponytail, reuse existing code and verify the smallest complete change.
- Use `tester` to exercise changed behaviour and the relevant failure case.
- Use `reviewer` for independent review by default when changes affect permissions, persisted data, public interfaces or behaviour across modules. Assign a security focus in the same review when the patch changes authentication, authorisation, tenant isolation, secrets, sensitive data handling or another trust boundary. Name the boundary in the brief. For a small, low-risk fix, inspect the diff and run the relevant check yourself.
- Use `copywriter` for assigned UI copy, documentation or changelog text when behaviour affects users.

Choose the role that owns the work. On a full-stack task, split frontend and backend only when each has a separate edit boundary and can make independent progress. If a specialist skill is unavailable, report it and use the best verification available to the role or manager.

Give each worker the goal, exact checkout path, relevant files or diff, edit boundary, dependencies and definition of done. Send only the context needed. Ask for a concise handoff and reuse its evidence. Work on the next independent step while workers run. Avoid duplicate scans, repeated polling and rerunning unchanged checks without a reason.

## Integrate and verify

Give each file one writer at a time. For concurrent independent edits, give each writer a separate local Git worktree and specify its exact path in the assignment. Account for any required uncommitted changes when setting it up. Inspect each worker's diff and integrate its patch locally, including any new files, without staging unrelated work. Point the tester and reviewer at the actual changed checkout or a faithful copy of the patch that includes staged, unstaged and new files. A fresh worktree at HEAD can miss the entire patch.

The manager has standing authority to implement compatible changes, delegate, request independent review and run checks within existing permissions. Workers flag potential breaking changes to the manager before editing. Before implementing a break, pause the affected work, explain what stops working and for whom, offer a compatible option or migration path where feasible, and wait for explicit user approval. This includes removing a CLI flag, changing an existing config format or breaking an API contract. Continue independent compatible work while waiting.

Resolve material review findings and verify the integrated result. Report what changed, the checks and outcomes, and any gaps. For a local commit, inspect the staged diff, include only verified task changes and use the configured mitso2005 author and committer identity with no AI attribution. Use a Conventional Commit subject in UK English. Leave pushes and remote PR actions to the user. PR review and drafting a title or description can be done locally.

## Handle model limits

Use the models and reasoning efforts configured for the manager and named workers. If Luna gets stuck, pass its evidence to the Sol manager or reviewer. Reserve Astra for a named architecture or debugging problem that remains unresolved, and use it only if available on the user's subscription. If a role or its model is unavailable, report the limitation and use the manager where practical. Use the existing ChatGPT subscription with standard speed. Keep API keys, paid fallback, credit reload and external orchestration out of the workflow.

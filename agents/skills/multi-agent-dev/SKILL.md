---
name: multi-agent-dev
description: Route Codex and Claude Code development tasks through one primary manager with risk-based delegation, patch integration and verification. Handle small and tightly sequential tasks directly.
---

# Multi-agent development

The primary thread, in Codex or Claude Code, is the manager and the user's point of contact. Only the manager delegates, integrates changes and commits. Workers report back to the manager. Follow the checkout's instructions, Git rules and existing sandbox and approval settings.

## Route by risk

Before delegating, write the acceptance criteria: the observable behaviour that proves the task is done. Give the same criteria to every worker on the task.

| Risk | Examples | Flow |
| --- | --- | --- |
| Small | Typo, config value, one-file fix with an obvious check | Manager only. Inspect the diff and run the relevant check. |
| Medium | Bounded feature or bug fix in familiar code | Manager or one writer, then one independent check by `tester` or `reviewer`. |
| High | Permissions, persisted data, public interfaces, cross-module behaviour, unfamiliar code | `explorer` if needed, one writer, then `tester` and `reviewer` on the frozen patch. |

Use the fewest workers that help. Keep at most three workers running at once, excluding the manager. Close each thread when its work is integrated or its findings are addressed.

- `explorer` traces an unfamiliar entry point, its callers and tests, and the likely edit points.
- `frontend` owns a bounded user-facing interface change. Name the screen or flow, design references and the viewports and states to verify.
- `worker` owns a bounded backend, data or CLI change.
- `tester` exercises the changed behaviour against the acceptance criteria, including the relevant failure case.
- `reviewer` independently reviews the patch. Assign a security focus when the patch changes authentication, authorisation, tenant isolation, secrets, sensitive data handling or another trust boundary, and name the boundary.
- `copywriter` owns UI copy, documentation or changelog text when there is enough of it to justify a thread. The manager or writer handles small text.

On a full-stack task, split frontend and backend only when each has a separate edit boundary and can make independent progress. If a specialist skill is unavailable, report it and use the best verification available.

## Brief and handoff

Brief every worker with:

```text
Goal:
Checkout path:
Files owned (edit only these; read-only roles own none):
Out of scope:
Acceptance criteria:
Checks to run:
```

Send only the context needed. Do not pass the writer's reasoning to the reviewer; give it the goal, criteria and diff. Ask every worker to hand back:

```text
Status: done | blocked | needs decision
Files changed:
Evidence: commands run and outcomes, or file and symbol references
Gaps and risks:
```

Work on the next independent step while workers run. Reuse handoff evidence. Avoid duplicate scans, repeated polling and rerunning unchanged checks without a reason.

## Integrate and verify

Give each file one writer at a time. Default to a single writer in the main checkout. Use separate local Git worktrees only when parallel edits are independent and clearly save time; give each writer its exact path and account for required uncommitted changes. A new worktree starts at HEAD, so uncommitted changes are not in it. Inspect each worker's diff and integrate its patch locally, including new files, without staging unrelated work.

Freeze the patch before testing and review. Point `tester` and `reviewer` at the actual changed checkout or a faithful copy that includes staged, unstaged and new files. A fresh worktree at HEAD can miss the entire patch. After fixes, recheck only what changed.

Read-only roles cannot be fully enforced: Codex roles share the manager's sandbox, and Claude Code roles keep Bash. Record `git status --short` before an `explorer` or `reviewer` run and compare it afterwards. Revert and report any edit they made.

Allow at most two fix rounds between a writer and its checks. If findings remain, take over the fix yourself or ask the user.

The manager has standing authority to implement compatible changes, delegate, request independent review and run checks within existing permissions. Workers flag potential breaking changes before editing. Before implementing a break, pause the affected work, explain what stops working and for whom, offer a compatible option or migration path where feasible, and wait for explicit user approval. This includes removing a CLI flag, changing an existing config format or breaking an API contract. Continue independent compatible work while waiting.

Resolve material review findings and verify the integrated result. Report what changed, the checks and outcomes, and any gaps.

## Commit

Commit only when the user asks. Inspect the staged diff, include only verified task changes and use the configured mitso2005 author and committer identity with no AI attribution. Use a Conventional Commit subject in UK English. Leave pushes and remote PR actions to the user. PR review and drafting a title or description can be done locally.

## Codex

Delegate when the routing above calls for it. The roles are installed in `~/.codex/agents`, and `agents.max_concurrent_threads_per_session` caps workers at three.

Use the models and reasoning efforts configured for the manager and named roles. If a Luna role gets stuck, pass its evidence to the manager or a Sol role. If a named architecture or debugging problem stays unresolved, suggest the user switch the manager to Astra with `/model`, if their subscription includes it. Use the existing ChatGPT subscription with standard speed. Keep API keys, paid fallback, credit reload and external orchestration out of the workflow.

## Claude Code

Delegate only when the user invokes `/multi-agent-dev` or asks for agents. Otherwise apply the same routing, criteria and checks with the manager doing the work. The roles are installed in `~/.claude/agents`: start one with the Agent tool and its name as the agent type. For a parallel writer, set `isolation: "worktree"` instead of making a worktree by hand.

Use the model and effort each role sets. If a Haiku role gets stuck, pass its evidence to the manager or a Sonnet role. Ponytail is a Codex plugin; in Claude Code `worker` reports it as unavailable and keeps to the smallest complete change.

## Unavailable roles

If a role, its model or a specialist skill is unavailable, report the limitation and use the manager where practical.

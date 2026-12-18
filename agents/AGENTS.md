# Personal agent instructions

These apply to every project. A project's own instructions add to them.

## Git
- Never push to a remote repository or otherwise change one, by any route. This includes `git push` in any form, `gh`, and GitHub connectors or MCP tools. Leave that to the user.
- Commit only when the user asks. In the multi-agent development workflow, only the primary thread commits, after verifying the changes and staging only work from the task. Workers hand back changes for the manager.
- Commits must use the configured Git identity, `mitso2005`, as both author and committer. Never override the name or email.
- Use Conventional Commits in UK English for Codex workflow commits.
- Never credit Claude, Codex or any other AI tool in a commit or pull request. No co-author trailers and no "Generated with" lines.
- Codex may review a PR or draft its title and description locally. The user handles all remote PR actions.
- Check `git status` before editing and preserve existing work.

## Working method
- In Codex, the primary thread uses the installed `$multi-agent-dev` skill for development and delegates only when its routing rules call for it.
- In Claude Code, the same skill runs as `/multi-agent-dev`. Delegate to its roles only when the user invokes it or asks for agents.
- Read the project's README, manifests and lockfiles, then use the tools, versions and package manager it declares.
- Follow existing conventions and reuse existing code. Keep changes focused on the task.
- Add a dependency only when the task needs it.
- When documentation conflicts with code, configuration or tests, mention it and treat the implementation as evidence of current behaviour.

## Secrets
- Never commit, print or log credentials, tokens or `.env` contents. Use placeholders in examples and dummy data in tests.

## Verification
- Run the relevant checks before calling work complete. Report what you ran and the result, and never claim a check passed if it was not run.

## Chat updates
- After every code change, briefly report in chat what changed, what it fixes or improves, and what it may affect or break.
- End the update with one concise suggested Conventional Commit subject in UK English, such as `chore: organise shared rules` or `feat!: move settings paths`.

## Machine-specific instructions
- If `~/.config/dotfiles/AGENTS.local.md` exists, is not empty and is not already loaded, read it before starting work.

# Project instructions

## Stack and commands

- Read the project README, manifests, and lockfiles for its layout and commands. Prefer Bun for JavaScript and TypeScript projects that use Bun, and uv for Python projects that use uv.
- Run `bun run check`, `bun run lint`, or the project’s test script when defined and relevant. For Python, use `uv run` with the project's documented test or lint command. Confirm the command and working directory before running it.
- Keep dependency and lockfile changes tied to the task. Use the Python version and JavaScript package manager declared by the project.

## Development conventions

- Follow the existing SvelteKit, TypeScript, and Tailwind conventions. Reuse shared components and follow the surrounding Svelte version and patterns.
- Keep credentials and server-only code in server-side modules. For configuration examples, use placeholders. Put machine-specific SSH and Tailscale settings in local files.
- Inspect `git status` before editing and preserve existing work. Make focused changes, run the relevant checks, and report the commands and results.

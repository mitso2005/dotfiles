# Ubuntu dotfiles

## Install

```bash
sudo apt install git openssh-client  # If needed
git clone git@github.com:mitso2005/dotfiles.git ~/.dotfiles
cd ~/.dotfiles
bash install-tools
bash setup
```

Open a new terminal. Setup sets the global Git identity to `mitso2005` and backs up replaced files. [GitHub SSH setup](https://docs.github.com/en/authentication/connecting-to-github-with-ssh)

Run `bash install-tools --skip-tailscale` if Windows handles Tailscale. Use a VS Code WSL terminal to install WSL extensions.

## Shell shortcuts

| Command | Use |
| --- | --- |
| `cdd` / `p` / `cdp` | Open dotfiles (`cdd`) or `~/projects` (`p`, `cdp`) |
| `p <name>` | Open a project or alias from `~/.config/dotfiles/projects.conf` |
| `..` / `...` | Go up one / two directories |
| `dotreload` / `banner` | Reload Bash settings / replay the Node.js banner |
| `g` / `gs` | Run Git / show status |
| `ga <path>` / `gc -m "message"` | Stage a path / commit staged changes |
| `gd` / `gds` / `gl` | Show unstaged diff / staged diff / recent commits |
| `gb` / `gsw <branch>` / `gnb <branch>` | List branches / switch / create and switch |
| `gf` / `gpl` / `gp` | Fetch / pull fast-forward only / push and set upstream if needed |

## Codex

```bash
cd ~/.dotfiles
sudo apt install python3-tomlkit  # If missing on an existing checkout
bash setup
codex app-server --strict-config --print-startup-config
codex login status  # Run codex login if signed out
codex
```

State the task normally. The manager chooses the workers, can reuse a role for independent work, and keeps at most three worker threads open. Use `$multi-agent-dev` to select the workflow explicitly.

| Agent | Use |
| --- | --- |
| Manager (primary thread) | Handles small tasks, delegates when useful, integrates and verifies changes. |
| [`frontend`](config/codex/agents/frontend.toml) | Builds and checks UI changes with Impeccable. |
| [`developer`](config/codex/agents/developer.toml) | Makes focused backend, data and CLI changes with Ponytail. |
| [`code_explorer`](config/codex/agents/code_explorer.toml) | Traces entry points, callers, dependencies and tests. |
| [`tester`](config/codex/agents/tester.toml) | Exercises changed behaviour and relevant failure cases. |
| [`reviewer`](config/codex/agents/reviewer.toml) | Reviews diffs independently, with a security focus for sensitive changes. |
| [`copywriter`](config/codex/agents/copywriter.toml) | Writes UI copy, documentation and changelogs. |
| `default` (built-in) | Handles general-purpose assignments. |
| `worker` (built-in) | Implements features and fixes. |
| `explorer` (built-in) | Reads the codebase to gather context. |

Use `/subagents` to switch threads, `/status` to check usage and permissions, and `/model` to check Sol and Luna after signing in. Run `codex update` if your CLI is behind.

- **Solo** — Run `bash -n setup` and report the result.
- **Feature** — Add a `check-config` command to this CLI. Preserve the file format and verify valid and malformed config.

Compare elapsed time, rework and allowance used on similar tasks during the one-week trial. [Usage dashboard](https://chatgpt.com/codex/settings/usage)

If Impeccable or Ponytail is missing from `/skills`, paste this into Codex and restart the chat after installation.

```text
$skill-installer Install the missing standalone skills into ~/.agents/skills.
Use pbakaus/impeccable at .agents/skills/impeccable and DietrichGebert/ponytail
at skills/ponytail. Preserve existing copies.
```

### Roll back Codex roles and defaults

Remove the links and restore the model, reasoning and worker cap from the backup path printed by setup. Delete those settings if setup created them.

```bash
cd ~/.dotfiles
codex_home=${CODEX_HOME:-$HOME/.codex}
for role in config/codex/agents/*.toml; do
    target="$codex_home/agents/${role##*/}"
    if [[ -L $target && $target -ef $role ]]; then unlink -- "$target"; fi
done
skill="$HOME/.agents/skills/multi-agent-dev"
if [[ -L $skill && $skill -ef agents/skills/multi-agent-dev ]]; then unlink -- "$skill"; fi
${EDITOR:-nano} "$codex_home/config.toml"
```

## Local config

Run `bash ~/.dotfiles/setup` after updating the checkout. Keep machine notes in `~/.config/dotfiles/AGENTS.local.md`. [Shared instructions](agents/AGENTS.md) · [Config and direct push rule](config/)

Banner credit to [ASCII Magic](https://www.ascii-magic.com/ascii/bosphorus-mosque-skyline). [MIT licence](banner/art/LICENSE)

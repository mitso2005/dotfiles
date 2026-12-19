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

## Codex and Claude Code agents

Codex and Claude Code share one development workflow, [`multi-agent-dev`](agents/skills/multi-agent-dev/SKILL.md), and one set of roles. Each role lives in [`agents/roles`](agents/roles), which generates the Codex and Claude Code agent files. After editing a role, run:

```bash
python3 agents/roles/build.py
```

Commit the source and the generated files together. Setup warns if they drift apart.

### Codex

```bash
cd ~/.dotfiles
sudo apt install python3-tomlkit  # If missing on an existing checkout
bash setup
codex app-server --strict-config --print-startup-config
codex login status  # Run codex login if signed out
codex
```

State the task normally. The manager routes it by risk, briefs workers with shared acceptance criteria, chooses the workers, can reuse a role for independent work, and keeps at most three worker threads open. Use `$multi-agent-dev` to select the workflow explicitly.

| Agent | Use | Codex | Claude Code |
| --- | --- | --- | --- |
| Manager (primary thread) | Handles small tasks, delegates when useful, integrates and verifies changes. | Your model | Your model |
| [`frontend`](agents/roles/frontend.md) | Builds and checks UI changes with Impeccable. | Sol, medium | Sonnet, medium |
| [`worker`](agents/roles/worker.md) | Makes focused backend, data and CLI changes, with Ponytail in Codex. Replaces Codex's built-in `worker`. | Sol, medium | Sonnet, medium |
| [`explorer`](agents/roles/explorer.md) | Traces entry points, callers, tests and likely edit points. Replaces Codex's built-in `explorer`. | Luna, high | Haiku, high |
| [`tester`](agents/roles/tester.md) | Checks each acceptance criterion and the relevant failure case. | Sol, medium | Sonnet, medium |
| [`reviewer`](agents/roles/reviewer.md) | Reviews diffs independently, with a security focus for sensitive changes. | Sol, high | Opus, high |
| [`copywriter`](agents/roles/copywriter.md) | Writes UI copy, documentation and changelogs. | Luna, high | Haiku, high |
| `default` (built-in) | Handles general-purpose assignments. | Your model | — |

Use `/subagents` to switch threads, `/status` to check usage and permissions, and `/model` to check Sol and Luna after signing in. Run `codex update` if your CLI is behind.

- **Solo** — Run `bash -n setup` and report the result.
- **Feature** — Add a `check-config` command to this CLI. Preserve the file format and verify valid and malformed config.

Compare elapsed time, rework and allowance used on similar tasks during the one-week trial. [Usage dashboard](https://chatgpt.com/codex/settings/usage)

The `frontend` and `worker` roles use the Impeccable and Ponytail plugins. Check they appear in `/skills`, and install them from `/plugins` if they are missing. Do not also install standalone copies.

### Claude Code

Setup links the skill into `~/.claude/skills` and the roles into `~/.claude/agents`. Run `/agents` to check that the six roles are listed. Claude Code only delegates when you ask, so start a task with `/multi-agent-dev` to use the roles. Without it, Claude follows the same criteria and checks on its own. Ponytail is not available in Claude Code.

### Roll back the roles and defaults

Remove the links and restore the model, reasoning and worker cap from the backup path printed by setup. Delete those settings if setup created them.

```bash
cd ~/.dotfiles
codex_home=${CODEX_HOME:-$HOME/.codex}
for role in config/codex/agents/*.toml; do
    target="$codex_home/agents/${role##*/}"
    if [[ -L $target && $target -ef $role ]]; then unlink -- "$target"; fi
done
for role in config/claude/agents/*.md; do
    target="$HOME/.claude/agents/${role##*/}"
    if [[ -L $target && $target -ef $role ]]; then unlink -- "$target"; fi
done
for skill in "$HOME/.agents/skills/multi-agent-dev" "$HOME/.claude/skills/multi-agent-dev"; do
    if [[ -L $skill && $skill -ef agents/skills/multi-agent-dev ]]; then unlink -- "$skill"; fi
done
${EDITOR:-nano} "$codex_home/config.toml"
```

## SSH aliases

Run `bash setup` to install shared MagicDNS aliases for Tailscale-connected devices.

| Alias | Destination |
| --- | --- |
| `proxmox1`, `constantinople` | Constantinople Proxmox host (root) |
| `proxmox2`, `thessaloniki`, `home-pve` | Thessaloniki Proxmox host (root) |
| `codex-vm` | Development VM |
| `second-brain` | Second Brain endpoint (an MCP identity may be a forced command, not a shell) |
| `belisarius-l`, `belisarius-w`, `justinian`, `theodora` | Client devices; SSH requires an enabled server and valid authentication |

The shared aliases are linked into `~/.config/dotfiles/ssh/tailscale.conf`.
Your private `~/.config/dotfiles/ssh/active.conf` remains local and takes
precedence when its Include comes first. Put actual IP overrides, login names,
and key paths there; never commit the populated file or private keys. An
[example](config/ssh/active.conf.example) is available. Existing specific SSH
settings are preserved. If the SSH config is itself a symlink or has conflicting
Include ordering, the installer prints manual instructions instead of rewriting it.

Check effective configuration without connecting:

```bash
ssh -G proxmox1 | grep -E '^(hostname|user) '
ssh -G codex-vm | grep -E '^(hostname|user) '
python3 -m unittest discover -s config/ssh -p 'test_*.py'
```

Aliases require MagicDNS to resolve the destination, an SSH service, and an
accepted host key. If short names do not resolve, set a verified `HostName`
locally in `active.conf`; do not disable host-key verification.

## Local config

Run `bash ~/.dotfiles/setup` after updating the checkout. Keep machine notes in `~/.config/dotfiles/AGENTS.local.md`. [Shared instructions](agents/AGENTS.md) · [Config and direct push rule](config/)

Banner credit to [ASCII Magic](https://www.ascii-magic.com/ascii/bosphorus-mosque-skyline). [MIT licence](banner/art/LICENSE)

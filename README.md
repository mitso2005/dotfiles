# Ubuntu dotfiles

## Install

On Ubuntu or WSL, run `sudo apt install git openssh-client` if needed. For an SSH clone, add your public key to GitHub. [GitHub SSH setup](https://docs.github.com/en/authentication/connecting-to-github-with-ssh)

Replace `OWNER/REPO` with this repository's GitHub path.

```bash
git clone git@github.com:OWNER/REPO.git ~/.dotfiles
bash ~/.dotfiles/install-tools
bash ~/.dotfiles/setup
```

Open a new terminal. Setup sets the global Git identity to `mitso2005` and backs up files it replaces. For an existing checkout, rerun setup after updating it.

Use `--skip-tailscale` if Windows already runs Tailscale. On WSL, run `install-tools` from a VS Code WSL terminal to install extensions there.

## Shortcut cheatsheet

| Shortcut | Action |
| --- | --- |
| `cdd` | Open the dotfiles checkout |
| `p` / `cdp` | Open `~/projects` |
| `p <name>` | Open a project or a shortcut from `~/.config/dotfiles/projects.conf` |
| `..` / `...` | Go up one / two directories |
| `dotreload` / `banner` | Reload Bash settings / replay the banner |
| `g` / `gs` | Run Git / show status |
| `ga <path>` / `gc -m "message"` | Stage a path / commit staged changes |
| `gd` / `gds` / `gl` | Show unstaged diff / staged diff / recent commits |
| `gb` / `gsw <branch>` / `gnb <branch>` | List branches / switch / create and switch |
| `gf` / `gpl` / `gp` | Fetch / pull fast-forward only / push and set upstream if needed |

## Config

[config/](config/) holds Starship, VS Code and [Codex rules](config/codex/rules/). Rerun setup after adding a rule or an [agent skill](agents/skills/). [Shared agent instructions](agents/AGENTS.md) apply to Codex and Claude Code. Keep machine-specific notes in `~/.config/dotfiles/AGENTS.local.md`.

The Codex push rule covers direct `git push`. Git options before `push`, aliases and other tools fall outside its scope.

The optional Node.js banner uses [Bosphorus Mosque Skyline by ASCII Magic](https://www.ascii-magic.com/ascii/bosphorus-mosque-skyline). [MIT licence](banner/art/LICENSE)

## Codex development workflow

On Ubuntu or WSL, run the following from your dotfiles checkout. Sign in with ChatGPT if `codex login status` reports that you are signed out.

```bash
sudo apt install python3-tomlkit  # Included by install-tools on a fresh setup
bash setup
codex --version
codex app-server --strict-config --print-startup-config
codex login status
codex
```

Setup merges the Sol/high manager defaults and three-worker cap into `${CODEX_HOME:-$HOME/.codex}/config.toml`, backs up edits and links six [worker roles](config/codex/agents/). It leaves existing user roles in place and warns about collisions. Trusted project or profile settings can override the user defaults. The startup check validates configuration loading. Codex 0.166.0 accepts these settings and discovers the roles, but its bundled catalog lacks Sol metadata. Use `/model` to check Sol and Luna in your signed-in session and `codex update` if your CLI is behind. [Subagent configuration](https://learn.chatgpt.com/docs/agent-configuration/subagents) · [Plus model availability](https://learn.chatgpt.com/docs/pricing)

When delegation helps, the manager can choose `frontend` with Impeccable for interface changes, `developer` with Ponytail for backend, data and CLI changes, and `reviewer` with a security focus when a patch changes a trust boundary.

If Impeccable or Ponytail is missing from `/skills`, paste this into Codex to install the standalone skills, then start a new chat. [Impeccable install guide](https://github.com/pbakaus/impeccable#installation) · [Ponytail install guide](https://github.com/DietrichGebert/ponytail/blob/main/INSTALL.md)

```text
$skill-installer Install the missing standalone skills into ~/.agents/skills.
Use pbakaus/impeccable at .agents/skills/impeccable and
DietrichGebert/ponytail at skills/ponytail. Preserve existing copies.
```

- **Solo** — `$multi-agent-dev Run bash -n setup and report the result. Leave files alone.`
- **Feature**, in a CLI project — `$multi-agent-dev Add a check-config command that validates the existing file format and reports the first error. Have a code_explorer trace config loading while you inspect the command tests. Review the public CLI change and exercise valid and malformed files.`

Use `/subagents` to inspect worker threads or return to the manager. Use `/status` to check the active model, permissions and usage. For the one-week trial, compare elapsed time, rework and allowance used on similar solo and delegated tasks. Record allowance before and after each run using the [usage dashboard](https://chatgpt.com/codex/settings/usage).

To roll back from this checkout, remove the installed links and edit the three settings back to their prior values using the backup path setup printed. If you made no later config edits, you can copy that backup over `$codex_home/config.toml` instead. For a fresh config, remove the two model defaults and the worker cap.

```bash
codex_home=${CODEX_HOME:-$HOME/.codex}
for role in config/codex/agents/*.toml; do
    target="$codex_home/agents/${role##*/}"
    if [[ -L $target && $target -ef $role ]]; then unlink -- "$target"; fi
done
skill="$HOME/.agents/skills/multi-agent-dev"
if [[ -L $skill && $skill -ef agents/skills/multi-agent-dev ]]; then unlink -- "$skill"; fi
${EDITOR:-nano} "$codex_home/config.toml"
```

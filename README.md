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

# Ubuntu dotfiles

Use the same checkout on native Ubuntu and Ubuntu on WSL. Starship shows Git state in the prompt, and Bash loads the aliases and banner.

## Setup

On a fresh Ubuntu account, install Git and the OpenSSH client if needed.

```bash
sudo apt-get update
sudo apt-get install git openssh-client
```

For an SSH clone, use an existing GitHub key or create one with `ssh-keygen -t ed25519`. Add the public key (the `.pub` file) to GitHub under **Settings → SSH and GPG keys**, then check the connection with `ssh -T git@github.com`. The default key path works without an SSH config file. [GitHub SSH setup](https://docs.github.com/en/authentication/connecting-to-github-with-ssh)

Replace `OWNER/REPOSITORY` with the GitHub path of this repository, then run the following on Ubuntu.

```bash
git clone git@github.com:OWNER/REPOSITORY.git "$HOME/.dotfiles"
bash "$HOME/.dotfiles/install-tools"
bash "$HOME/.dotfiles/setup"
```

Open a new terminal. Setup adds the loader to `~/.bashrc` and prints the paths of any backups it creates. To load the current session, run `source "$HOME/.dotfiles/load.bash"`. Run `dotreload` after editing `load.bash`. Starship reads [config/starship.toml](config/starship.toml). The prompt uses ASCII symbols and works with a standard terminal font. For a matching terminal palette, use plum `#21182B` for the background, parchment `#F3E7D3` for text, and gold `#E7BF72` for accents.

If you set up an older checkout, rerun `bash ~/.dotfiles/setup` after updating it and open a new terminal. This refreshes the VS Code settings link and the Starship config path.

## Startup banner

The Bosphorus skyline animates above the first prompt in a local interactive Bash terminal. Type as usual. The animation loops until you submit your first command, then it freezes before that command runs. It shows the computer's hostname, the Ubuntu environment, available RAM, and disk space. Resizing the terminal or pressing `Ctrl+C` also ends playback.

The banner runs offline and needs Node.js. If the loader finds no compatible runtime, Bash skips the banner and goes straight to the prompt. Small terminals and SSH sessions also skip it at startup. Set `DOTFILES_NO_ANIMATION=1` before sourcing `load.bash` to skip the animation. Run `banner` to replay the skyline on demand.

The animation uses [Bosphorus Mosque Skyline by ASCII Magic](https://www.ascii-magic.com/ascii/bosphorus-mosque-skyline). The scene and drawing utilities are from [ASCII Magic revision `b324cb0`](https://github.com/kailashsr38/ascii-magic-art/tree/b324cb0c60b38cadbf02659b1d3d9d6af2d0a4e1), with its [MIT license](banner/art/LICENSE).

## Install tools once

Run this from Ubuntu as your regular user:

```bash
bash "$HOME/.dotfiles/install-tools"
```

It installs Git, the OpenSSH client, GitHub CLI (`gh`), ripgrep (`rg`), tmux, curl, and Python 3 through Ubuntu's package manager. It uses the official installers for Starship, Codex, Claude Code, and Tailscale. It checks your PATH for each tool and skips tools that are already available. System packages may request `sudo`. You can run the command again if an install fails partway through.

If Windows already handles Tailscale for your WSL environment, use `bash "$HOME/.dotfiles/install-tools" --skip-tailscale`. Tailscale recommends running on the Windows host alone in that configuration. When you need Ubuntu itself to join a tailnet, run `sudo tailscale up` after installation and sign in. Run `gh auth login`, `codex`, or `claude` when you want to sign in to those tools. [Tailscale on WSL](https://tailscale.com/docs/install/windows/wsl2) · [Starship](https://starship.rs/guide/) · [Codex CLI](https://learn.chatgpt.com/docs/codex/cli) · [Claude Code](https://code.claude.com/docs/en/setup)

## Directory shortcuts

Keep the dotfiles checkout at `~/.dotfiles` and your code under `~/projects`. Use `cdd` for dotfiles, `cdp` or `p` for `~/projects`, `..` for the parent directory, and `...` for two levels up. `p example` opens `~/projects/example` by default.

To give a project a shorter name or jump directly to a subfolder, add a line to your local `~/.config/dotfiles/projects.conf`. Use a shortcut, a space, and then the path. A relative path starts at `~/projects`. Absolute paths and paths starting with `~/` also work. Changes take effect the next time you run `p`.

```text
docs example-app/docs
demo ~/other-projects/demo
```

Keep the real mappings in that local file. To use a different projects root, set `DOTFILES_PROJECTS_DIR` to its absolute path in `~/.bashrc`.

## Git shortcuts

| Shortcut | Action |
| --- | --- |
| `gs` | Show the branch and working tree |
| `ga <path>` | Stage the specified path |
| `gd` / `gds` | Review unstaged / staged changes |
| `gc -m "message"` | Commit the staged changes |
| `gl` | Show the last 12 commits for the current branch |
| `gb` / `gsw <branch>` | List / switch branches |
| `gnb <branch>` | Create and switch to a new branch, starting at `HEAD` by default |
| `gf` | Fetch |
| `gpl` | Fast-forward-only pull |
| `gp` | Push the current branch. The first default push sets its upstream. |

For example, `gnb feat/search` creates and selects a new branch. After committing, run `gp`. With a normal `origin` remote, it publishes `feat/search` and starts tracking `origin/feat/search`. The Git push settings apply to this shortcut. [Git push settings](https://git-scm.com/docs/git-config#Documentation/git-config.txt-pushautoSetupRemote)

A prompt like `app [main] @a1b2c3d [!1 +2 ?1 ^2]` shows the directory, branch, current commit, one modified file, two staged files, one untracked file, and two commits ahead of the tracking branch. `v1` means one commit behind. The ahead and behind counts use the local tracking reference, which updates when you fetch. `gl` shows recent commit hashes and subjects. [Starship Git modules](https://starship.rs/config/#git-status)

## Git identity

Setup sets the global Git identity in Ubuntu to `mitso2005 <164467195+mitso2005@users.noreply.github.com>` for both author and committer. Repository-specific identity settings can override it.

## Agent instructions

Codex reads [the shared instructions](agents/AGENTS.md) through `~/.codex/AGENTS.md`. Claude Code imports them through `~/.claude/CLAUDE.md`. If a Codex `AGENTS.override.md` exists, it takes precedence. Use `~/.config/dotfiles/AGENTS.local.md` for machine-specific instructions. Claude imports it, and the shared instructions tell Codex to read it when it contains content. Setup copies existing Codex instructions there if the local file is missing or empty and backs up the replaced file. [Codex instructions](https://learn.chatgpt.com/docs/agent-configuration/agents-md) · [Claude Code instructions](https://code.claude.com/docs/en/memory)

After changing code, agents summarize what changed, what it improves, and what it could affect. They end the chat update with a suggested Conventional Commit subject.

To share a skill, add a directory such as `agents/skills/my-skill/` containing `SKILL.md` and rerun setup. Setup links each skill into `~/.agents/skills/` and `~/.claude/skills/`. If the name is taken, setup warns and leaves the existing entry in place.

### Push and attribution

The shared instructions reserve remote repository changes, including opening pull requests, for you. Setup links the [Codex push rule](config/codex/rules/no-push.rules) and any other `*.rules` files in [config/codex/rules/](config/codex/rules/) into `~/.codex/rules/`. Add new shared rules there and rerun setup. The local `default.rules` stays in place. A compatibility symlink keeps existing push-rule links working after an update.

Setup also adds Claude Code Bash deny entries for direct `git push` commands. The Codex prefix rule matches `git push` and its arguments. Commands such as `git -C dir push`, `git -c key=value push`, the `gp` alias, and remote changes through connectors fall outside that prefix. The shared instructions cover those routes.

Setup disables Claude's commit and pull request attribution text and session links. Codex removed the older `commit_attribution` setting before version 0.176.0. The shared instructions tell both agents to omit AI credit. [Claude attribution settings](https://code.claude.com/docs/en/settings-reference#attribution) · [Codex attribution removal](https://github.com/openai/codex/pull/22412)

### Impeccable

Install Impeccable as a plugin after signing in to each tool. In Codex, open `/plugins` and select Impeccable, or run `codex plugin add impeccable@openai-curated-remote` from your shell. In Claude Code, it may already be installed through your account. If it is missing from Installed in `/plugin`, run these commands from your shell. Keep plugin-managed skills out of `agents/skills/`. [Codex plugins](https://learn.chatgpt.com/docs/plugins) · [Impeccable install options](https://impeccable.style/docs/)

```bash
claude plugin marketplace add pbakaus/impeccable
claude plugin install impeccable@impeccable
```

## VS Code

Setup links [settings.json](config/vscode/settings.json) to `~/.vscode-server/data/Machine/settings.json` on WSL or to `~/.config/Code/User/settings.json` on native Ubuntu when VS Code is available or that user directory already exists. Setup backs up existing settings first. In a VS Code WSL window, open **Preferences: Open Remote Settings (JSON)** to check the settings.

`install-tools` installs missing IDs from [extensions.txt](config/vscode/extensions.txt). On WSL, open a VS Code window connected to Ubuntu and run the installer from its integrated terminal so the CLI uses the WSL extension host. If you ran the installer before opening that window, rerun it from the integrated terminal. [VS Code on WSL](https://code.visualstudio.com/docs/remote/wsl#_managing-extensions)

## Repository layout

| Path | Purpose |
| --- | --- |
| [setup](setup) | Apply user settings, links and the Bash loader |
| [install-tools](install-tools) | Install shared tools and VS Code extensions |
| [load.bash](load.bash) | Shell startup |
| [agents/](agents/) | Shared agent instructions and individual skills |
| [config/](config/) | Starship prompt, Codex push rule, and VS Code settings and extension IDs |
| [banner/](banner/) | Banner renderer and its artwork |
| [.gitattributes](.gitattributes) | LF line endings |

Keep credentials, login state, SSH keys and host aliases, project mappings, employer or project settings, trusted project lists, MCP servers, and approval allowlists on the machine or in the relevant project.

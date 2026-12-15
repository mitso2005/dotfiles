# Ubuntu dotfiles

Use the same checkout on both Ubuntu machines. Starship shows Git state in the prompt, and Bash loads the aliases and banner. Keep `uv`, Bun, Codex, and Claude Code in your normal PATH. Each project owns its Python version, dependency lockfiles, and SvelteKit or Tailwind settings.

## Setup

Put this directory at `~/.dotfiles`. Install [Starship](https://starship.rs/guide/#step-1-install-starship) in Ubuntu and make it available on your PATH. The prompt uses ASCII symbols and works with a standard terminal font. For a matching terminal palette, use plum `#21182B` for the background, parchment `#F3E7D3` for text, and gold `#E7BF72` for accents.

On the personal machine, run:

```bash
bash "$HOME/.dotfiles/setup" home
```

On the work machine, run:

```bash
bash "$HOME/.dotfiles/setup" work
```

Setup adds the loader to `~/.bashrc` and selects the local SSH aliases. Open a new terminal or load the current session with `source "$HOME/.dotfiles/load.bash"`. Run `dotreload` after editing `load.bash`. Starship reads `starship.toml` from this checkout. Edit `banner.txt` to swap the artwork and run `banner` to preview it. The banner appears once per local interactive shell and stays quiet over SSH.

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
| `gf` / `gpl` | Fetch / fast-forward-only pull |
| `gp` | Push the current branch. The first default push sets its upstream. |

For example, `gnb feat/search` creates and selects a new branch. After committing, run `gp`. With a normal `origin` remote, it publishes `feat/search` and starts tracking `origin/feat/search`. The Git push settings apply to this shortcut. [Git push settings](https://git-scm.com/docs/git-config#Documentation/git-config.txt-pushautoSetupRemote)

A prompt like `app [main] @a1b2c3d [!1 +2 ?1 ^2]` shows the directory, branch, current commit, one modified file, two staged files, one untracked file, and two commits ahead of the tracking branch. `v1` means one commit behind. The ahead and behind counts use the local tracking reference, which updates when you fetch. `gl` shows recent commit hashes and subjects. [Starship Git modules](https://starship.rs/config/#git-status)

## Git identity

For a fresh Ubuntu account, copy your GitHub-provided `noreply` address from [GitHub email settings](https://github.com/settings/emails). To use that identity by default for Git in Ubuntu, replace the placeholders locally:

```bash
git config --global user.name 'YOUR-GITHUB-USERNAME'
git config --global user.email 'YOUR-GITHUB-NOREPLY-ADDRESS'
```

For a single repository, run these in its checkout with `--local` in place of `--global`. The setup script leaves identity and credential settings to each machine. [GitHub commit email settings](https://docs.github.com/en/account-and-profile/how-tos/email-preferences/setting-your-commit-email-address)

## Home and work SSH aliases

Both profiles use the same Bash prompt, Git shortcuts, and tools. Setup prepares two local files and selects one with an `active.conf` symlink.

- `~/.config/dotfiles/ssh/home.conf`
- `~/.config/dotfiles/ssh/work.conf`

Uncomment and customize the examples in the relevant file. Use `home-*` and `work-*` names so destinations are easy to spot. Setup adds one include at the top of `~/.ssh/config` and saves a backup of that file before the first change. To let profile selection control aliases you previously added directly to `~/.ssh/config`, move those entries into the corresponding profile file.

Use `ssh -G home-pve` or `ssh -G work-app` to inspect the effective host and user. Then test the connection from that Ubuntu shell. Profile selection changes the aliases. Reachability still depends on that machine’s DNS, tailnet routes, and access. Keep the real host list, SSH keys, Git credentials, and agent logins on each machine. Use your existing Git identity on both. [OpenSSH config](https://man.openbsd.org/ssh_config) · [Tailscale MagicDNS](https://tailscale.com/docs/features/magicdns)

## Agent instructions

Use `examples/AGENTS.md` as a starting point for each project. Add the confirmed dev, check and test commands, the important directories, and project-specific conventions. Codex reads `AGENTS.md`. Recent Claude Code versions can also read it directly when the project has no Claude instructions taking precedence. If the project uses a `CLAUDE.md`, add `@AGENTS.md` to import the shared instructions, as shown in the example. Keep enduring personal preferences in your user-level agent files. [Codex instructions](https://learn.chatgpt.com/docs/agent-configuration/agents-md) · [Claude Code instructions](https://code.claude.com/docs/en/memory)

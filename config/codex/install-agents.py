"""Merge the development defaults and install standalone Codex roles."""

from collections.abc import MutableMapping
import os
from pathlib import Path
import stat
import sys
import tempfile

try:
    import tomlkit
except ModuleNotFoundError:
    sys.exit("Codex config setup needs python3-tomlkit. Run sudo apt install python3-tomlkit and rerun setup.")


def warn(message):
    print(f"Warning: {message}", file=sys.stderr)


def update_config(path):
    # Preserve a user-managed config symlink and edit its target atomically.
    path = path.resolve()
    exists = path.exists()
    original = path.read_bytes() if exists else b""
    config = tomlkit.parse(original.decode("utf-8"))
    agents = config.setdefault("agents", tomlkit.table())
    if not isinstance(agents, MutableMapping):
        raise ValueError("Expected an agents table")

    config["model"] = "gpt-6.2-sol"
    config["model_reasoning_effort"] = "high"
    # Use one spelling of the cap so an existing legacy alias cannot shadow it.
    cap_key = "max_concurrent_threads_per_session"
    if "max_threads" in agents and cap_key not in agents:
        cap_key = "max_threads"
    elif "max_threads" in agents:
        del agents["max_threads"]
    agents[cap_key] = 3
    updated = tomlkit.dumps(config).encode("utf-8")

    if updated != original:
        with tempfile.NamedTemporaryFile(dir=path.parent, prefix=f".{path.name}.", delete=False) as output:
            pending = Path(output.name)
            try:
                output.write(updated)
                if exists:
                    os.fchmod(output.fileno(), stat.S_IMODE(path.stat().st_mode))
                output.close()
                if path.exists() != exists or (exists and path.read_bytes() != original):
                    raise ValueError("Config changed during setup. Rerun setup")
                if exists:
                    with tempfile.NamedTemporaryFile(
                        dir=path.parent, prefix=f"{path.name}.before-dotfiles.", delete=False
                    ) as backup:
                        backup.write(original)
                    print(f"Backup saved to {backup.name}", flush=True)
                pending.replace(path)
            finally:
                pending.unlink(missing_ok=True)

    features = config.get("features", {})
    disabled = isinstance(features, MutableMapping) and features.get("multi_agent") is False
    if agents.get("enabled") is False or disabled:
        warn("Multi-agent tools are disabled in your Codex config. Enable them there to use the roles.")
    return agents


def install_roles(sources, destination, configured_agents):
    destination.mkdir(exist_ok=True)
    sources = sorted(sources.glob("*.toml"))
    managed = {(destination / path.name): path for path in sources}
    names_in_use = set(configured_agents)
    for path in destination.glob("*.toml"):
        if path.is_symlink() and path.readlink() == managed.get(path):
            continue
        try:
            name = tomlkit.parse(path.read_text(encoding="utf-8")).get("name")
        except (OSError, UnicodeError, ValueError):
            continue  # Leave existing files, including invalid roles, alone.
        if isinstance(name, str):
            names_in_use.add(name)

    for target, source in managed.items():
        installed = target.is_symlink() and target.readlink() == source
        if source.stem in names_in_use:
            if installed:
                target.unlink()
            warn(f"Leaving existing Codex role {source.stem}. Rename it if you want the dotfiles role.")
            continue
        if installed:
            continue
        try:
            target.symlink_to(source)
        except FileExistsError:
            warn(f"Leaving existing Codex agent file at {target}.")


codex_home, role_sources = map(Path, sys.argv[1:])
try:
    configured_agents = update_config(codex_home / "config.toml")
except (OSError, ValueError):
    sys.exit(f"Cannot safely merge settings into {codex_home / 'config.toml'}. Check the file and rerun setup.")
install_roles(role_sources, codex_home / "agents", configured_agents)

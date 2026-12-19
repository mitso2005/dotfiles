"""Install portable SSH aliases without replacing private host configuration."""

from pathlib import Path
import os
import re
import shutil
import stat
import sys
import tempfile


LOCAL = 'Include ~/.config/dotfiles/ssh/active.conf'
SHARED = 'Include ~/.config/dotfiles/ssh/tailscale.conf'


def exact_include(text, directive):
    # Accept indentation and the common case-insensitive spelling; never
    # attempt to reinterpret other OpenSSH directives or wildcard Includes.
    return re.search(r'^\s*' + re.escape(directive).replace(r'\ ', r'\s+')
                     + r'\s*(?:#.*)?$', text, re.MULTILINE | re.IGNORECASE)


def write_new(path, data, mode=0o600):
    fd, temporary = tempfile.mkstemp(prefix=f'.{path.name}.', dir=path.parent)
    candidate = Path(temporary)
    try:
        with os.fdopen(fd, 'wb') as f:
            f.write(data)
        os.chmod(candidate, mode)
        candidate.replace(path)
    finally:
        candidate.unlink(missing_ok=True)


def install(home, source):
    ssh_dir = home / '.ssh'
    configuration = home / '.config' / 'dotfiles' / 'ssh'
    ssh_dir.mkdir(mode=0o700, parents=True, exist_ok=True)
    configuration.mkdir(mode=0o700, parents=True, exist_ok=True)
    active = configuration / 'active.conf'
    shared = configuration / 'tailscale.conf'
    config = ssh_dir / 'config'

    # Leave private overrides exactly as they are, including a pre-existing
    # symlink. A new file contains only an explanatory comment.
    if not active.exists() and not active.is_symlink():
        write_new(active, b'# Local SSH overrides. Keep this file private.\n')
    if shared.exists() or shared.is_symlink():
        if not shared.is_symlink() or shared.resolve() != source.resolve():
            raise SystemExit(f'Existing shared SSH alias file differs: {shared}. '
                             'Review it manually; no existing alias file was replaced.')
    else:
        shared.symlink_to(source.resolve())

    # Do not replace or edit a symlinked SSH config: its owner may manage it
    # with another system. The aliases remain available for a manual Include.
    if config.is_symlink():
        print(f'SSH config is a symlink; add these to its intended source manually:\n'
              f'{LOCAL}\nHost *\n    {SHARED}', file=sys.stderr)
        return
    if config.exists() and not config.is_file():
        raise SystemExit(f'Not a regular SSH configuration file: {config}')

    old = config.read_bytes() if config.exists() else b''
    text = old.decode('utf-8')
    local = exact_include(text, LOCAL)
    fallback = exact_include(text, SHARED)
    if local and fallback and local.start() > fallback.start():
        print('SSH local Include appears after shared Include; correct its order manually.',
              file=sys.stderr)
        return
    if not local:
        text = LOCAL + '\n' + text
    if not fallback:
        # Append only at the end; an explicit Host * ends any prior Host/Match
        # block. Existing specific settings therefore keep first-match priority.
        text = text.rstrip('\n') + '\n\n# Shared Tailscale fallback aliases\nHost *\n    ' + SHARED + '\n'
    updated = text.encode('utf-8')
    if updated == old:
        return
    mode = stat.S_IMODE(config.stat().st_mode) if config.exists() else 0o600
    if config.exists():
        fd, backup = tempfile.mkstemp(prefix='config.before-dotfiles.', dir=ssh_dir)
        os.close(fd)
        shutil.copy2(config, backup)
        print(f'SSH configuration backup: {backup}')
    write_new(config, updated, mode)
    print('Installed shared Tailscale SSH aliases; local overrides preserved.')


if __name__ == '__main__':
    install(Path.home(), Path(__file__).with_name('tailscale.conf'))

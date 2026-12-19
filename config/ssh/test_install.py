import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from install import LOCAL, SHARED, install


SOURCE = Path(__file__).with_name('tailscale.conf')


class SSHInstallTest(unittest.TestCase):
    def test_preserves_local_and_is_idempotent(self):
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory)
            local = home / '.config/dotfiles/ssh'
            local.mkdir(parents=True)
            (home / '.ssh').mkdir()
            active = local / 'active.conf'
            original = b'Host home-pve\n    HostName private-local-override\n    User root\n'
            active.write_bytes(original)
            config = home / '.ssh/config'
            config.write_text(f'{LOCAL}\n\nHost custom\n    HostName example\n', encoding='utf-8')
            install(home, SOURCE)
            first = config.read_bytes()
            self.assertEqual(active.read_bytes(), original)
            self.assertEqual(first.decode().count(LOCAL), 1)
            self.assertEqual(first.decode().count(SHARED), 1)
            self.assertIn('Host custom', first.decode())
            install(home, SOURCE)
            self.assertEqual(config.read_bytes(), first)
            self.assertEqual(active.read_bytes(), original)

    def test_new_home(self):
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory)
            install(home, SOURCE)
            config = (home / '.ssh/config').read_text()
            self.assertLess(config.index(LOCAL), config.index(SHARED))
            self.assertTrue((home / '.config/dotfiles/ssh/active.conf').is_file())

    @unittest.skipUnless(shutil.which('ssh'), 'OpenSSH not installed')
    def test_openssh_resolution_and_local_override(self):
        # Some Windows sandbox temp paths contain a literal '#' that OpenSSH
        # treats as a comment in an Include, even inside quotes.
        with tempfile.TemporaryDirectory(dir=Path.cwd()) as directory:
            home = Path(directory)
            install(home, SOURCE)
            conf = home / '.config/dotfiles/ssh'
            local = conf / 'active.conf'
            local.write_text('Host codex-vm\n    HostName private-local-override\n'
                             '    User local-user\n', encoding='utf-8')
            # ssh -F does not change the caller's home directory, so replace
            # tilde paths with fixture absolute paths for this parser test.
            config = home / '.ssh/config'
            shared = conf / 'tailscale.conf'
            config.write_text(config.read_text().replace(LOCAL, f'Include "{local.as_posix()}"')
                              .replace(SHARED, f'Include "{shared.as_posix()}"'), encoding='utf-8')

            def resolved(alias):
                result = subprocess.run(['ssh', '-G', '-F', str(config), alias],
                                        capture_output=True, check=True, text=True)
                return dict(line.split(' ', 1) for line in result.stdout.splitlines() if ' ' in line)

            self.assertEqual(resolved('proxmox1')['hostname'], 'constantinople')
            self.assertEqual(resolved('home-pve')['hostname'], 'thessaloniki')
            self.assertEqual(resolved('proxmox2')['user'], 'root')
            self.assertEqual(resolved('codex-vm')['hostname'], 'private-local-override')
            self.assertEqual(resolved('codex-vm')['user'], 'local-user')


if __name__ == '__main__':
    unittest.main()

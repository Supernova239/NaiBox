"""Build and verify the Windows x64 ZIP from an isolated Python environment."""
import hashlib
from importlib.metadata import distribution
import os
from pathlib import Path
import shutil
import subprocess
import sys
import sysconfig
from tempfile import TemporaryDirectory
from zipfile import ZipFile


def main():
    if sysconfig.get_platform() != 'win-amd64':
        sys.exit('Use x64 Python on Windows.')
    os.chdir(Path(__file__).resolve().parent)
    # Avoid collecting DLLs from unrelated programs on the developer's PATH.
    system = Path(os.environ['SystemRoot'])
    paths = [Path(sys.executable).parent, sys.base_prefix, system / 'System32', system]
    env = dict(os.environ, PATH=os.pathsep.join(map(str, paths)), PYTHONNOUSERSITE='1')
    env.pop('PYTHONPATH', None)
    subprocess.run([sys.executable, '-m', 'PyInstaller', '--noconfirm', 'NaiBox.spec'],
                   env=env, check=True)

    app = Path('dist/NaiBox')
    notices = app / 'licenses'
    shutil.copytree('licenses', notices)
    shutil.copyfile('README.md', app / 'README.md')
    shutil.copyfile('LICENSE', app / 'LICENSE')
    (app / 'docs').mkdir()
    for guide in ('guide.md', 'release.md'):
        shutil.copyfile(Path('docs') / guide, app / 'docs' / guide)
    shutil.copyfile(Path(sys.base_prefix) / 'LICENSE.txt', notices / 'Python.txt')
    for name in ('pywin32', 'playwright', 'pyee', 'greenlet', 'typing-extensions', 'pyinstaller'):
        package = distribution(name)
        for file in package.files:
            if file.parts[1:2] == ('licenses',):
                dest = notices / name / Path(*file.parts[2:])
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(package.locate_file(file), dest)

    archive = Path(shutil.make_archive('dist/NaiBox-windows-x64', 'zip', 'dist', app.name))
    checksum = archive.with_suffix('.zip.sha256')
    checksum.unlink(missing_ok=True)
    with TemporaryDirectory(prefix='NaiBox 测试 ') as folder, ZipFile(archive) as bundle:
        bundle.extractall(folder)
        exe = Path(folder) / app.name / 'NaiBox.exe'
        env.update(LOCALAPPDATA=folder, PATH=os.pathsep.join(map(str, paths[-2:])))
        subprocess.run([exe, '--smoke-test'], cwd=folder, env=env, check=True, timeout=90)
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    checksum.write_text(f'{digest}  {archive.name}\n', encoding='ascii')
    print(f'{archive.name}  {archive.stat().st_size / 1024**2:.1f} MiB  {digest}')


if __name__ == '__main__':
    main()

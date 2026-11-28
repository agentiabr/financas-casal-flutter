# -*- coding: utf-8 -*-
"""
Bump version tool for ControlPig:
Reads current version from pubspec.yaml and automatically increments version code and patch version.
Syncs assets/index.html APP_BUILD_VERSION.
"""
import re
import sys

def bump_version():
    with open('pubspec.yaml', 'r', encoding='utf-8') as f:
        pub = f.read()

    m = re.search(r'version:\s*(\d+)\.(\d+)\.(\d+)\+(\d+)', pub)
    if not m:
        print("Erro: formato de versao nao encontrado em pubspec.yaml")
        sys.exit(1)

    major = int(m.group(1))
    minor = int(m.group(2))
    patch = int(m.group(3))
    build = int(m.group(4))

    old_version_str = f"{major}.{minor}.{patch}+{build}"
    new_patch = patch + 1
    new_build = build + 1
    new_version_str = f"{major}.{minor}.{new_patch}+{new_build}"

    pub = pub.replace(f"version: {old_version_str}", f"version: {new_version_str}", 1)
    with open('pubspec.yaml', 'w', encoding='utf-8') as f:
        f.write(pub)

    print(f"pubspec.yaml atualizado: {old_version_str} -> {new_version_str}")

    with open('assets/index.html', 'r', encoding='utf-8') as f:
        idx = f.read()

    idx_m = re.search(r'window\.APP_BUILD_VERSION\s*=\s*"[^"]+";', idx)
    if idx_m:
        old_idx = idx_m.group(0)
        new_idx = f'window.APP_BUILD_VERSION = "{new_version_str}";'
        idx = idx.replace(old_idx, new_idx, 1)
        with open('assets/index.html', 'w', encoding='utf-8') as f:
            f.write(idx)
        print(f"assets/index.html APP_BUILD_VERSION atualizado para {new_version_str}")
    else:
        print("Aviso: window.APP_BUILD_VERSION nao encontrado em assets/index.html")

    return new_version_str

if __name__ == '__main__':
    bump_version()

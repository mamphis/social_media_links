#!/usr/bin/env python3
"""Create a zipfile of the current directory.

The zip filename is the current directory name lower-cased with spaces
replaced by underscores (e.g. "My Dir" -> "my_dir.zip").

All files are included except those matched by glob patterns listed
in the `.buildignore` file at the repository root. Lines starting with
# or blank lines are ignored.
"""
from pathlib import Path
import fnmatch
import zipfile
import sys


def read_buildignore(root: Path):
    p = root / '.buildignore'
    patterns = []
    if not p.exists():
        return patterns
    for line in p.read_text().splitlines():
        s = line.strip()
        if not s or s.startswith('#'):
            continue
        patterns.append(s)
    return patterns


def is_ignored(rel_posix: str, patterns):
    for pat in patterns:
        # match against posix-style relative path
        if fnmatch.fnmatch(rel_posix, pat):
            return True
    return False


def create_zip(root: Path, out_name: str, patterns):
    out_path = root / out_name
    with zipfile.ZipFile(out_path, 'w', compression=zipfile.ZIP_DEFLATED) as zf:
        for p in sorted(root.rglob('*')):
            if p.is_dir():
                continue
            # skip the output zip if it already exists in the tree
            try:
                if p.resolve() == out_path.resolve():
                    continue
            except Exception:
                pass
            rel = p.relative_to(root).as_posix()
            if is_ignored(rel, patterns):
                continue
            zf.write(p, arcname=rel)


def main():
    root = Path.cwd()
    out_name = root.name.lower().replace(' ', '_') + '.zip'
    patterns = read_buildignore(root)
    create_zip(root, out_name, patterns)
    print(f'Created {out_name}')


if __name__ == '__main__':
    try:
        main()
    except Exception as e:
        print('Error:', e, file=sys.stderr)
        sys.exit(1)
#!/usr/bin/env python3

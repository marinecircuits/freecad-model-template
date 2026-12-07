"""Package the validated, versioned CAD files as one ZIP per release bundle."""

import hashlib
import json
import sys
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile


def main():
    tag = sys.argv[1]
    dist = Path('dist')
    config = json.loads(Path('release-bundles.json').read_text())
    shared = [dist / name for name in config['shared']]
    for name in config.get('optional_shared', []):
        path = dist / name
        if path.is_file():
            shared.append(path)

    bundles = config['bundles']
    if not bundles:
        raise SystemExit('Define at least one release bundle in release-bundles.json')

    output = dist / 'release'
    output.mkdir()
    for name, parts in bundles.items():
        files = set(shared)
        for part in parts:
            for extension in ('FCStd', 'step', 'stl'):
                files.add(dist / f'{part}-{tag}.{extension}')

        with ZipFile(output / f'{name}-{tag}.zip', 'w', compression=ZIP_DEFLATED) as archive:
            checksums = []
            for path in sorted(files):
                data = path.read_bytes()
                archive.writestr(path.name, data)
                checksums.append(f'{hashlib.sha256(data).hexdigest()}  {path.name}\n')
            archive.writestr('SHA256SUMS', ''.join(checksums))


if __name__ == '__main__':
    main()

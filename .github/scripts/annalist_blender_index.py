#!/usr/bin/env python3
"""Blender extension repository listing (API v1) for the Annalist add-on.

    annalist_blender_index.py <add-on.zip> <archive_url> <out/index.json>

Writes the same entry `blender --command extension server-generate` would,
except that archive_url is absolute (the GitHub Release asset). Blender checks
the downloaded archive against archive_size / archive_hash.
"""
import hashlib
import json
import os
import sys
import tomllib
import zipfile

# PkgManifest fields Blender lists for a package ([build] is not listed)
FIELDS = ('schema_version', 'id', 'name', 'tagline', 'version', 'type', 'maintainer', 'license',
          'blender_version_min', 'blender_version_max', 'website', 'copyright', 'permissions',
          'tags', 'platforms', 'wheels')


def manifest_of(zip_path):
    with zipfile.ZipFile(zip_path) as zf:
        # at the root, or inside a single top-level folder (as Blender accepts)
        names = [n for n in zf.namelist() if n.rstrip('/').split('/')[-1] == 'blender_manifest.toml' and n.count('/') <= 1]
        if len(names) != 1:
            raise SystemExit('expected one blender_manifest.toml in ' + zip_path)
        return tomllib.loads(zf.read(names[0]).decode('utf-8'))


def main(zip_path, url, out):
    m = manifest_of(zip_path)
    entry = {k: m[k] for k in FIELDS if k in m}
    if len(entry.get('tagline', '')) > 64:
        raise SystemExit('tagline longer than 64 characters: Blender rejects it')
    with open(zip_path, 'rb') as fh:
        data = fh.read()
    entry['archive_url'] = url
    entry['archive_size'] = len(data)
    entry['archive_hash'] = 'sha256:' + hashlib.sha256(data).hexdigest()
    os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
    with open(out, 'w', encoding='utf-8') as fh:
        json.dump({'version': 'v1', 'blocklist': [], 'data': [entry]}, fh, indent=2, ensure_ascii=False)
        fh.write('\n')
    print('wrote', out, '->', entry['id'], entry['version'])


if __name__ == '__main__':
    if len(sys.argv) != 4:
        raise SystemExit(__doc__)
    main(*sys.argv[1:])

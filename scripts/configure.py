"""Renseigne l'identifiant éditeur et le dépôt GitHub avant publication.

Usage : python3 scripts/configure.py <identifiant-editeur> [https://github.com/compte/depot]
"""
import json, pathlib, re, sys

if len(sys.argv) not in (2, 3):
    sys.exit(__doc__)
root = pathlib.Path(__file__).resolve().parent.parent
manifest = json.loads((root/'package.json').read_text(encoding='utf-8'))
manifest['publisher'] = sys.argv[1]
if len(sys.argv) == 3:
    url = sys.argv[2].rstrip('/').removesuffix('.git')
    if not re.fullmatch(r'https://github\.com/[\w.-]+/[\w.-]+', url):
        sys.exit('Adresse GitHub attendue : https://github.com/compte/depot')
    manifest['repository'] = {'type': 'git', 'url': url + '.git'}
    manifest['bugs'] = {'url': url + '/issues'}
    readme = (root/'README.md').read_text(encoding='utf-8')
    readme = readme.replace('<!-- screenshots -->',
        '![Retro 2000 editor](images/editor.png)\n\n![Retro 2000 desktop](images/desktop.png)')
    (root/'README.md').write_text(readme, encoding='utf-8')
(root/'package.json').write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')
print('package.json mis à jour')

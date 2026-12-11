import json
from pathlib import Path

root = Path(__file__).resolve().parent
source = root / 'src'
dist = root / 'docs'
projects = json.loads((source / 'projects.json').read_text(encoding='utf-8'))
script = 'const projects=' + json.dumps(projects, ensure_ascii=False, separators=(',', ':')) + ';\n'
script += (source / 'app.js').read_text(encoding='utf-8')
assert '</script' not in script.lower()
html = (source / 'index.html').read_text(encoding='utf-8').replace('<!-- APP -->', '<script>' + script + '</script>')
(dist / 'index.html').write_text(html, encoding='utf-8')
(dist / 'style.css').write_text((source / 'style.css').read_text(encoding='utf-8'), encoding='utf-8')
for project in projects:
    for name in project['cover'] + [item[0] for item in project['artifacts']]:
        assert (dist / 'assets' / (name + '.webp')).is_file(), name
print('Built 8 native case studies with embedded content and verified asset references.')

"""Publish no files externally. Assemble and check two allow-listed zip files."""
from pathlib import Path
import base64
import hashlib
import json
import subprocess
import sys
from zipfile import ZipFile, ZIP_DEFLATED

root=Path(__file__).resolve().parents[1]
folder=root/'delivery'
folder.mkdir(exist_ok=True)
subprocess.run([sys.executable,'src/check.py'],cwd=root,check=True)
subprocess.run(['node','tests/render.cjs'],cwd=root,check=True)
public=[root/'dist'/name for name in ('index.html','sw.js')]
project=[root/name for name in ('.github/workflows/pages.yml','.gitignore','.gitattributes',
          'LICENSE','LICENSES/CC-BY-NC-SA-4.0.txt',
          'stjz.glb','stjz.blend','README.md','CREDITS.md','requirements.txt')]
for sub,allowed in [('src',{'.py','.js','.cjs','.css','.html'}),('tests',{'.py','.cjs'}),
                    ('previews',{'.webp','.png','.jpg','.json','.html'}),('docs',{'.md','.json'})]:
    for f in sorted((root/sub).rglob('*')):
        if f.is_file() and f.suffix in allowed and not f.is_symlink() and '__pycache__' not in f.parts:
            project.append(f)
project.extend(public)
offline=subprocess.check_output(['node','src/readme_images.cjs','--offline'],cwd=root)
# A single comparison file can travel separately from the repository.
# Inside the archive the same gallery reads WebP files next to index.html.
gallery=root/'previews'/'paths'
compare=(gallery/'index.html').read_text('utf8')
photos={f.name:'data:image/webp;base64,'+base64.b64encode(f.read_bytes()).decode()
        for f in sorted(gallery.glob('*.webp'))}
assert len(photos)==14
slot='id="embedded">{}</script>'
assert compare.count(slot)==1
compare=compare.replace(slot,'id="embedded">'+json.dumps(photos)+'</script>')
compare=compare.replace('../../dist/', '../dist/').replace('../locations.html','../previews/locations.html')
compare=compare.replace('../hillside/', '../previews/hillside/')
(folder/'compare.html').write_text(compare,encoding='utf8')
hashes=[]
for name,files,base in [('stjz-pages.zip',public,root/'dist'),('stjz-project.zip',project,root)]:
    target=folder/name
    with ZipFile(target,'w',compression=ZIP_DEFLATED,compresslevel=7) as z:
        for f in files:
            z.write(f,f.relative_to(base).as_posix())
        if files is project:
            z.writestr('README.offline.md',offline)
    with ZipFile(target) as z:
        assert z.testzip() is None
        assert len(z.namelist())==len(files)+int(files is project)
        if files is project:
            assert z.read('README.offline.md')==offline
        assert all(z.read(f.relative_to(base).as_posix())==f.read_bytes() for f in files)
        print(name,len(z.namelist()),'files',target.stat().st_size,'bytes')
    hashes.append(hashlib.sha256(target.read_bytes()).hexdigest()+'  '+name)
(folder/'SHA256SUMS.txt').write_text('\n'.join(hashes)+'\n','ascii')

"""Exercise the public screenshot index and compare its files with the local renders.

By default stage a fresh site without accessing the network.
With --online check the deployed Pages URLs, including the version query.
"""
import argparse
import json
import re
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from html.parser import HTMLParser
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from urllib.request import urlopen
from urllib.parse import urljoin

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://nu0txer.github.io/stjz/previews/'
MIME = {'.webp': 'image/webp', '.jpg': 'image/jpeg', '.png': 'image/png'}


class Gallery(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links, self.images = [], []
        self.meta = {}

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'meta':
            key = attrs.get('property') or attrs.get('name', '')
            if key.startswith(('og:', 'twitter:')):
                assert key not in self.meta, key
                self.meta[key] = attrs['content']
        if tag == 'img':
            assert attrs['alt'].strip()
            self.images.append(attrs['src'])
        if tag == 'a' and '?v=' in attrs['href']:
            self.links.append(attrs['href'])


def get(url, expected_type):
    with urlopen(url, timeout=40) as response:
        assert response.status == 200 and response.geturl() == url, url
        assert response.headers.get_content_type() == expected_type, url
        return response.read()


def check_share(meta, url, cover):
    assert meta['og:url'] == url
    assert meta['og:image'] == meta['twitter:image'] == cover
    assert meta['og:image:type'] == 'image/jpeg'
    assert (meta['og:image:width'], meta['og:image:height']) == ('1280', '640')
    assert meta['twitter:card'] == 'summary_large_image'
    for key in ('title', 'description', 'image:alt'):
        assert meta['og:'+key] == meta['twitter:'+key] and meta['og:'+key].strip()


def check(stage, online):
    root = stage/'previews'
    index = (root/'index.html').read_bytes()
    if online:
        live = get(BASE, 'text/html')
        assert live.replace(b'\r\n', b'\n') == index.replace(b'\r\n', b'\n'), 'Stale Pages gallery'
    # An implicit icon request would go to the account root, outside /stjz/.
    assert b'<link rel="icon" href="data:,' in index
    gallery = Gallery()
    gallery.feed(index.decode('utf8'))
    assert gallery.links == gallery.images
    readme = (ROOT/'README.md').read_text(encoding='utf8')
    links = re.findall(r'!\[[^\]]+\]\(([^)]+)\)', readme)
    sources = (ROOT/'docs'/'校园图集.md').read_text(encoding='utf8')
    files = re.findall(r'!\[[^\]]+\]\(\.\./previews/([^)]+)\)', sources)
    # A refreshed poster can still link to the former viewpoint. Numbered
    # WebP files use scene indices. Custom close-ups have their own poses.
    presets = json.loads((ROOT/'previews'/'cameras.json').read_text(encoding='utf8'))
    for page in (sources, readme):
        for photo, target in re.findall(r'!\[[^\]]+\]\(([^)]+)\)\]\(([^)]+)\)', page):
            match = re.search(r'/previews/(\d{2})\.webp(?:\?.*)?$', photo)
            if not match:
                continue
            number = int(match[1])
            prefix = urljoin(BASE, '../') + '#v3/'
            assert target.startswith(prefix), photo
            scene, mode, *pose = map(float, target[len(prefix):].split(','))
            assert scene == number and mode == 1 and len(pose) == 7, photo
            assert all(abs(presets[number][key] - value) < 1e-6
                       for key, value in zip('xyzaewh', pose)), ('stale viewpoint', photo)
    assert [src.split('?')[0] for src in gallery.images] == files
    assert len(set(gallery.images)) == len(gallery.images) == 60
    assert len(set(links)) == len(links) >= 9
    assert set(links[1:]) <= {urljoin(BASE, src) for src in gallery.images}
    site = urljoin(BASE, '../')
    cover = links[0]
    assert cover.startswith(BASE+'cover.jpg?v=') and f']({cover})]({site})' in readme
    check_share(gallery.meta, BASE, cover)
    viewer = Gallery()
    html = get(site, 'text/html') if online else (stage/'index.html').read_bytes()
    viewer.feed(html.split(b'</head>', 1)[0].decode('utf8'))
    check_share(viewer.meta, site, cover)
    assert b'CC BY-NC-SA 4.0' in index and b'OpenStreetMap' in index
    assert {'44.webp','45.webp'} <= {src.split('?')[0] for src in gallery.images}
    expected = {'index.html', 'sw.js', 'previews/index.html'}

    def check_one(src):
        rel, version = src.split('?v=')
        file = root/rel
        assert file.resolve().is_relative_to(root) and file.suffix in MIME
        original = (ROOT/'previews'/rel).read_bytes()
        assert sha256(original).hexdigest()[:12] == version, rel
        assert file.read_bytes() == original, rel
        if online:
            assert get(urljoin(BASE, src), MIME[file.suffix]) == original, rel
        return 'previews/'+rel

    with ThreadPoolExecutor(4) as pool:
        expected.update(pool.map(check_one, [cover.removeprefix(BASE), *gallery.images]))
    actual = {p.relative_to(stage).as_posix() for p in stage.rglob('*') if p.is_file()}
    assert expected == actual, expected ^ actual
    for name in ('index.html', 'sw.js'):
        assert (stage/name).read_bytes() == (ROOT/'dist'/name).read_bytes()
    print(f'Pages share tags, cover and {len(gallery.images)} gallery images verified.', 'Online.' if online else 'Local stage.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--online', action='store_true')
    args = parser.parse_args()
    with TemporaryDirectory() as temp:
        stage = Path(temp)/'public'
        subprocess.run(['node', 'src/readme_images.cjs', '--stage', str(stage)], cwd=ROOT, check=True)
        check(stage, args.online)

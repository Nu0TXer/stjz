"""Exercise the public screenshot index and compare its files with the local renders.

By default stage a fresh site without accessing the network.
With --online check the deployed Pages URLs, including the version query.
"""
import argparse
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

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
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
    assert [src.split('?')[0] for src in gallery.images] == files
    assert len(set(gallery.images)) == len(gallery.images) == 60
    assert len(set(links)) == len(links) >= 9
    assert set(links) <= {urljoin(BASE, src) for src in gallery.images}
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
        expected.update(pool.map(check_one, gallery.images))
    actual = {p.relative_to(stage).as_posix() for p in stage.rglob('*') if p.is_file()}
    assert expected == actual, expected ^ actual
    for name in ('index.html', 'sw.js'):
        assert (stage/name).read_bytes() == (ROOT/'dist'/name).read_bytes()
    print(f'Pages gallery and {len(gallery.images)} images match original renders.', 'Online verified.' if online else 'Local stage verified.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--online', action='store_true')
    args = parser.parse_args()
    with TemporaryDirectory() as temp:
        stage = Path(temp)/'public'
        subprocess.run(['node', 'src/readme_images.cjs', '--stage', str(stage)], cwd=ROOT, check=True)
        check(stage, args.online)

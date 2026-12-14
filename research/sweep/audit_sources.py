"""Offline anchor audit: python audit_sources.py open8 DIR [DIR ...]
Supply saved House HTML files named after the last URL component.
Output hashes cover the original bytes. This checks location, not legal meaning.
"""
from collections import defaultdict
from hashlib import sha256
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
import json
import sys

from check_partition import read


class Locations(HTMLParser):
    def __init__(self):
        super().__init__()
        self.text_count = 0
        self.positions = defaultdict(set)
        self.skip = 0

    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style'):
            self.skip += 1
        elif not self.skip:
            for name, value in attrs:
                if name == 'id' or (tag == 'a' and name == 'name'):
                    self.positions[value].add(self.text_count)

    def handle_endtag(self, tag):
        if tag in ('script', 'style'):
            self.skip = max(0, self.skip - 1)

    def handle_data(self, text):
        if not self.skip:
            self.text_count += len(''.join(text.split()))


def audit(data, dirs):
    pages = defaultdict(set)
    for key, record in data['追補'].items():
        if key not in data['未確定']:
            raise ValueError(f'{key} missing from pending')
        for url in record['資料']:
            link = urlsplit(url)
            if link.hostname == 'www.shugiin.go.jp' and link.fragment:
                pages[Path(link.path).name].add(link.fragment)
    if not pages:
        raise ValueError('no House fragments')
    hashes = {}
    for name, anchors in sorted(pages.items()):
        files = [p / name for p in dirs if (p / name).is_file()]
        if not files:
            raise FileNotFoundError(name)
        raw = files[0].read_bytes()
        if any(other.read_bytes() != raw for other in files[1:]):
            raise ValueError(f'conflicting snapshots for {name}')
        tags = Locations()
        tags.feed(raw.decode('cp932', errors='replace'))
        tags.close()
        for anchor in anchors:
            offsets = tags.positions[anchor]
            if len(offsets) != 1 or tags.text_count in offsets:
                raise ValueError(f'{name}#{anchor} missing, ambiguous or empty')
        hashes[name] = sha256(raw).hexdigest()
    return dict(pages=len(pages), fragments=sum(map(len, pages.values())), sha256=hashes)


if __name__ == '__main__':
    sample = Locations()
    sample.feed('<a name="x"></a> <a name="x"></a>A<a id="y"></a>B<a id="y"></a>')
    if sample.positions['x'] != {0} or sample.positions['y'] != {1, 2}:
        raise RuntimeError('anchor controls failed')
    print(json.dumps(audit(read(sys.argv[1]), list(map(Path, sys.argv[2:]))), indent=2))

"""Check the rendered example site after building with Hugo 0.91.2."""
import base64
import re
import json
import pathlib
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from urllib.parse import urlparse

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '/tmp/still-light-preview')
class Document(HTMLParser):
    def __init__(self):
        super().__init__(); self.links=[]; self.ids=[]; self.main=0
    def handle_starttag(self, tag, attrs):
        attrs=dict(attrs)
        if tag=='main': self.main+=1
        if 'id' in attrs: self.ids.append(attrs['id'])
        if tag in ('script','link','img'):
            url=attrs.get('src',attrs.get('href',''))
            if url.startswith('/') and not url.startswith('//'): self.links.append(urlparse(url).path)
        if tag=='a' and attrs.get('href','').startswith('/'): self.links.append(urlparse(attrs['href']).path)

count=0
for page in root.rglob('*.html'):
    text=page.read_text()
    if '<main' not in text: continue  # Hugo pagination aliases are redirects.
    doc=Document();doc.feed(text)
    assert doc.main==1, page
    assert len(doc.ids)==len(set(doc.ids)), f'duplicate IDs: {page}'
    assert '<html lang="en">' in text and 'charset="utf-8"' in text, page
    for path in doc.links:
        target=root/path.lstrip('/')
        if path.endswith('/'): target=target/'index.html'
        # custom.css is supplied by Micro.blog, absent in a standalone fixture.
        if path=='/custom.css': continue
        assert target.exists(), f'{page}: missing {path}'
    count+=1
for path in ['index.html','page/2/index.html','page/3/index.html','archive/index.html','photos/index.html','about/index.html','post/4/index.html','categories/notes/index.html','assets/fonts/outfit-variable.woff2','assets/fonts/syne-variable.woff2']:
    assert (root/path).exists(), f'missing fixture output {path}'
for name in ['feed.xml','podcast.xml','sitemap.xml','rsd.xml']: ET.parse(root/name)
for name in ['feed.json','podcast.json','archive/index.json','photos/index.json']: json.loads((root/name).read_text())
css=(root/'assets/css/stilllight.css').read_text()
embedded=re.findall(r'data:font/woff2;base64,([A-Za-z0-9+/=]+)', css)
assert len(embedded)==2, 'Both fonts must survive a text-only Micro.blog clone'
for encoded,name in zip(embedded,['syne-variable.woff2','outfit-variable.woff2']):
    assert base64.b64decode(encoded)==(root/'assets/fonts'/name).read_bytes(), name
home=(root/'index.html').read_text();page2=(root/'page/2/index.html').read_text()
assert 'Featured writing' in home and 'feature-photo' in home
assert 'Featured writing' not in page2
assert 'note-entry' in page2 and 'e-content' in page2
assert 'dt-published' in home and 'h-feed' in home
print(f'PASS: {count} HTML pages, local assets/links, pagination, notes, featured image, XML and JSON feeds')

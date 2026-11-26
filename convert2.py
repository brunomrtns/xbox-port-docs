# -*- coding: utf-8 -*-
import fitz, os, re, html as htmllib

os.chdir(os.path.dirname(os.path.abspath(__file__)))
os.makedirs('md', exist_ok=True)

pdfs = ['gcn3-instruction-set-architecture.pdf',
        'vega-7nm-shader-instruction-set-architecture.pdf',
        'amd_zen2_hotchips2019.pdf',
        'lisa_su_hotchips2019.pdf',
        'amd-rdna-whitepaper.pdf']
for pdf in pdfs:
    doc = fitz.open(os.path.join('raw', pdf))
    out = os.path.join('md', pdf.replace('.pdf', '.md'))
    with open(out, 'w', encoding='utf-8') as f:
        f.write("# %s\n\n*%d paginas - extraido com PyMuPDF*\n" % (pdf, doc.page_count))
        for i, page in enumerate(doc):
            text = page.get_text().strip()
            f.write("\n## [p. %d]\n\n" % (i + 1))
            f.write(text if text else "*[pagina: conteudo visual - pouco texto extraivel]*")
            f.write("\n")
    print(pdf, doc.page_count, 'paginas')

# HTML -> md simples: extrai main/article, remove scripts/styles/tags
import html.parser

class Extractor(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.skip = 0
        self.parts = []
        self.intitle = False
        self.title = []
    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style', 'noscript', 'svg'):
            self.skip += 1
        elif tag in ('h1','h2','h3','h4') and not self.skip:
            self.parts.append('\n\n' + '#'*int(tag[1]) + ' ')
        elif tag in ('p','div','section','article','li','tr','br') and not self.skip:
            self.parts.append('\n')
        elif tag == 'title' and not self.skip:
            self.intitle = True
    def handle_endtag(self, tag):
        if tag in ('script', 'style', 'noscript', 'svg') and self.skip:
            self.skip -= 1
        elif tag == 'title':
            self.intitle = False
    def handle_data(self, data):
        if self.intitle:
            self.title.append(data)
            return
        if self.skip:
            return
        t = data.strip()
        if t:
            self.parts.append(t + ' ')

htmls = ['llvm-amdgpu-usage.html', 'wddm-architecture.html',
         'd3d12-programming-guide.html', 'gdk-hub.html']
for name in htmls:
    src = os.path.join('raw', name)
    with open(src, encoding='utf-8', errors='replace') as fh:
        content = fh.read()
    ex = Extractor()
    ex.feed(content)
    body = ''.join(ex.parts)
    body = re.sub(r'\n{3,}', '\n\n', body)
    body = re.sub(r'[ \t]+', ' ', body)
    title = ' '.join(ex.title).strip() or name
    md = '# %s\n\n*fonte: %s — convertido de HTML (nav/scripts removidos)*\n\n%s\n' % (title, name, body.strip())
    out = os.path.join('md', name.replace('.html', '.md'))
    with open(out, 'w', encoding='utf-8') as fh:
        fh.write(md)
    print(name, '->', os.path.basename(out), len(body), 'chars')

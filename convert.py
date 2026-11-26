# -*- coding: utf-8 -*-
import fitz, os

os.chdir(os.path.dirname(os.path.abspath(__file__)))
os.makedirs('md', exist_ok=True)

for pdf in ['HotChips2020_GPU_Microsoft_Jeff_Andrews_v2.pdf',
            'rdna2-shader-instruction-set-architecture.pdf']:
    doc = fitz.open(os.path.join('raw', pdf))
    out = os.path.join('md', pdf.replace('.pdf', '.md'))
    with open(out, 'w', encoding='utf-8') as f:
        f.write("# %s\n\n*%d paginas - extraido com PyMuPDF*\n" % (pdf, doc.page_count))
        for i, page in enumerate(doc):
            text = page.get_text().strip()
            f.write("\n## [p. %d]\n\n" % (i + 1))
            f.write(text if text else "*[slide: conteudo visual - pouco texto extraivel]*")
            f.write("\n")
    print(pdf, doc.page_count, 'paginas ->', out)

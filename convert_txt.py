# -*- coding: utf-8 -*-
import os, re, html

os.chdir(os.path.dirname(os.path.abspath(__file__)))
os.makedirs('md', exist_ok=True)

txts = [f for f in os.listdir('raw') if f.lower().endswith('.txt')]
for name in txts:
    src = os.path.join('raw', name)
    with open(src, encoding='utf-8', errors='replace') as fh:
        lines = fh.read().splitlines()
    # drop obvious junk: cookie/consent/nav boilerplate lines
    junk = re.compile(r'(cookie|consent|newsletter|subscribe|share:|all rights reserved|privacy policy|terms of (use|service)|manage cookies|accept all)', re.I)
    kept = []
    for ln in lines:
        s = ln.strip()
        if not s:
            kept.append('')
            continue
        if junk.search(s) and len(s) < 300:
            continue
        kept.append(ln.rstrip())
    # collapse >2 blank lines
    out_lines, blanks = [], 0
    for ln in kept:
        if ln == '':
            blanks += 1
            if blanks <= 1:
                out_lines.append('')
        else:
            blanks = 0
            out_lines.append(ln)
    title = out_lines[0].strip()[:120] if out_lines else name
    body = '\n'.join(out_lines).strip()
    md = '# %s\n\n*fonte: %s — convertido de txt para markdown (limpeza leve de boilerplate)*\n\n%s\n' % (title, name, body)
    out = os.path.join('md', os.path.splitext(name)[0].replace(' ', '_') + '.md')
    with open(out, 'w', encoding='utf-8') as fh:
        fh.write(md)
    print(name, '->', os.path.basename(out), len(body), 'chars')

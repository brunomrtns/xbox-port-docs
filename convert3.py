# -*- coding: utf-8 -*-
import os, re, html.parser
os.chdir(os.path.dirname(os.path.abspath(__file__)))

class Ex(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(); self.skip=0; self.parts=[]; self.title=[]; self.intitle=False
    def handle_starttag(self,t,a):
        if t in ('script','style','noscript','svg'): self.skip+=1
        elif t in ('h1','h2','h3','h4') and not self.skip: self.parts.append('\n\n'+'#'*int(t[1])+' ')
        elif t in ('p','div','section','article','li','tr','br','table') and not self.skip: self.parts.append('\n')
        elif t=='title': self.intitle=True
    def handle_endtag(self,t):
        if t in ('script','style','noscript','svg') and self.skip: self.skip-=1
        elif t=='title': self.intitle=False
    def handle_data(self,d):
        if self.intitle: self.title.append(d); return
        if self.skip: return
        s=d.strip()
        if s: self.parts.append(s+' ')

for name in os.listdir('sources'):
    if not name.endswith('.html'): continue
    src=os.path.join('sources',name)
    content=open(src,encoding='utf-8',errors='replace').read()
    e=Ex(); e.feed(content)
    body=''.join(e.parts)
    body=re.sub(r'\n{3,}','\n\n',body); body=re.sub(r'[ \t]+',' ',body)
    title=' '.join(e.title).strip() or name
    md='# %s\n\n*fonte: sources/%s — HTML→markdown (nav/scripts removidos)*\n\n%s\n'%(title,name,body.strip())
    out=os.path.join('md','src-'+name.replace('.html','.md'))
    open(out,'w',encoding='utf-8').write(md)
    print(name,'->',os.path.basename(out),len(body),'chars')

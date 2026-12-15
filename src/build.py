import re,sys
s=open(sys.argv[1],encoding='utf-8').read()
s=s.replace(".ready .hero .rv{opacity:1;transform:none}",".ready .hero .rv{opacity:1;transform:none}\n.ready .hero .w>span{transform:none}") if ".ready .hero .w>span" not in s else s
s=s.replace("var hh=document.querySelector('.hero h1');\n","").replace("started=true;hh.classList.add('in-view');","started=true;")
U=lambda i,w:f"https://images.unsplash.com/photo-{i}?auto=format&amp;fit=crop&amp;w={w}&amp;q=80"
def rep(m,ws,base):
    i=m.group(1); return f'<img src="{U(i,base)}" srcset="'+', '.join(f'{U(i,w)} {w}w' for w in ws)+'"'
s=re.sub(r'<img uh="([\w-]+)"',lambda m:rep(m,[900,1400,1800,2400],1800),s)
s=re.sub(r'<img u="([\w-]+)"',lambda m:rep(m,[400,700,1100,1600,2000],1100),s)
s=s.replace('alt="" loading="lazy">','alt="" loading="lazy" decoding="async">')
open(sys.argv[2],'w',encoding='utf-8',newline='\n').write(s)
print('written',len(s))

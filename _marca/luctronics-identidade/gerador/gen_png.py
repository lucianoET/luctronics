import os
from render import render_svg
L='out/logo'; P='out/logo/png'; os.makedirs(P,exist_ok=True)
for f in sorted(os.listdir(L)):
    if not f.endswith('.svg'): continue
    b=f[:-4]
    if b.startswith('simbolo') or b=='favicon':
        sizes=[512,1024] if b!='favicon' else [16,32,48,180,192,512]
        for s in sizes: render_svg(f'{L}/{f}',f'{P}/{b}-{s}.png',width=s,height=s)
    else:
        for w in [600,1200,2400]: render_svg(f'{L}/{f}',f'{P}/{b}-{w}w.png',width=w)

"""render.py: SVG/HTML -> PNG via Chrome headless (fundo transparente)."""
import subprocess, os, re, sys, tempfile
def svg_size(p):
    s=open(p).read(); m=re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"',s); return float(m[1]),float(m[2])
def render_svg(svg, png, width=None, height=None):
    w,h=svg_size(svg)
    if width: height=round(h*width/w)
    elif height: width=round(w*height/h)
    else: width,height=round(w),round(h)
    html=f'<html><body style="margin:0;background:transparent"><img src="file://{os.path.abspath(svg)}" style="display:block;width:{width}px;height:{height}px"></body></html>'
    f=tempfile.NamedTemporaryFile('w',suffix='.html',delete=False); f.write(html); f.close()
    render_html(f.name, png, width, height, transparent=True)
def render_html(html, png, w, h, transparent=False, scale=1):
    args=['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--hide-scrollbars',
          f'--window-size={w},{h}',f'--force-device-scale-factor={scale}',f'--screenshot={os.path.abspath(png)}']
    if transparent: args.append('--default-background-color=00000000')
    args.append('file://'+os.path.abspath(html))
    subprocess.run(args,check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
def pdf(html, out):
    subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--no-pdf-header-footer',
        f'--print-to-pdf={os.path.abspath(out)}','file://'+os.path.abspath(html)],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)

from pathlib import Path
from math import sin,cos,pi
from xml.sax.saxutils import escape
import random, subprocess, re, xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'profile/assets'; OUT.mkdir(parents=True,exist_ok=True)
rng=random.Random(17)
NS='http://www.w3.org/2000/svg'
ET.register_namespace('', NS)
def t(x,y,s,size=22,color='#e9ebf8',weight=400,fa=False,anchor=None):
    return f'<text x="{x}" y="{y}" font-family="{"Noto Sans Arabic" if fa else "Inter"}, sans-serif" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor or ("end" if fa else "start")}">{escape(s)}</text>'
def base(w,h,title,desc):
    return f'''<svg xmlns="{NS}" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc"><title id="title">{escape(title)}</title><desc id="desc">{escape(desc)}</desc><defs>
    <linearGradient id="bg" x2="1" y2="1"><stop stop-color="#111023"/><stop offset=".55" stop-color="#12182b"/><stop offset="1" stop-color="#0a1821"/></linearGradient>
    <linearGradient id="accent"><stop stop-color="#a78bfa"/><stop offset=".5" stop-color="#68a4ff"/><stop offset="1" stop-color="#53e4d3"/></linearGradient>
    <radialGradient id="glow"><stop stop-color="#7557e8" stop-opacity=".32"/><stop offset="1" stop-color="#7557e8" stop-opacity="0"/></radialGradient>
    <radialGradient id="aqua"><stop stop-color="#31aebf" stop-opacity=".25"/><stop offset="1" stop-color="#31aebf" stop-opacity="0"/></radialGradient>
    <linearGradient id="petal" x2=".8" y2="1"><stop stop-color="#b8a0ff"/><stop offset=".48" stop-color="#5055ab"/><stop offset="1" stop-color="#174d68"/></linearGradient>
    <linearGradient id="paper" x2=".8" y2="1"><stop stop-color="#f3dfb8"/><stop offset=".6" stop-color="#dbbf91"/><stop offset="1" stop-color="#a68a61"/></linearGradient>
    <linearGradient id="wing" x2=".9" y2="1"><stop stop-color="#d6fffd"/><stop offset=".35" stop-color="#60cffe"/><stop offset=".75" stop-color="#3559bc"/><stop offset="1" stop-color="#141c59"/></linearGradient>
    <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="#94a9cd" stroke-opacity=".055"/></pattern>
    <pattern id="weave" width="8" height="8" patternUnits="userSpaceOnUse"><path d="M0 0L8 8M8 0L0 8" stroke="#e0ba9a" stroke-opacity=".17" stroke-width=".7"/></pattern>
    </defs><style>
    .orbit{{animation:orbit 36s linear infinite;transform-box:fill-box;transform-origin:center}} .orbit2{{animation:orbit 48s linear infinite reverse;transform-box:fill-box;transform-origin:center}} .pulse{{animation:pulse 5s ease-in-out infinite}} .flow{{stroke-dasharray:5 12;animation:flow 5s linear infinite}} .hover{{animation:hover 5s ease-in-out infinite}} .wl{{transform-origin:0 0;animation:flap 1.8s ease-in-out infinite}} .wr{{transform-origin:0 0;animation:flap 1.8s ease-in-out infinite}} @keyframes orbit{{to{{transform:rotate(360deg)}}}} @keyframes pulse{{50%{{opacity:.35}}}} @keyframes flow{{to{{stroke-dashoffset:-68}}}} @keyframes hover{{50%{{transform:translateY(-8px)}}}} @keyframes flap{{50%{{transform:scaleX(.48)}}}} @media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
    </style><rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="20" fill="url(#bg)" stroke="#39405c"/><rect x="1" y="1" width="{w-2}" height="{h-2}" rx="20" fill="url(#grid)"/>'''
def poly(n,a,b):
    return ' '.join(f'{cos(i*pi/n)* (a if i%2==0 else b):.2f},{sin(i*pi/n)*(a if i%2==0 else b):.2f}' for i in range(2*n))
def brand_mark():
    # Vector interpretation of the founder-supplied Farada symbol; original proportions retained.
    return '<defs><linearGradient id="brandF" gradientUnits="userSpaceOnUse" x1="500" y1="350" x2="740" y2="850"><stop stop-color="#942af8"/><stop offset=".28" stop-color="#4a38fa"/><stop offset=".53" stop-color="#1479ff"/><stop offset=".78" stop-color="#00c9e6"/><stop offset="1" stop-color="#00f5b9"/></linearGradient></defs><g fill="url(#brandF)" transform="translate(-100 -117) scale(.43) translate(-438 -350)"><path d="M438 626V493C438 414 498 350 572 350H900Q903 350 899 354L838 420Q815 446 780 446H570Q533 446 533 482V512Q533 538 514 555Z"/><path d="M438 891V741Q438 716 457 696L609 553Q625 539 651 539H825Q829 539 825 543L763 608Q741 635 711 635H576Q541 635 541 669V765Q541 792 522 810L441 891Q438 894 438 891Z"/></g>'

def flower():
    s='<g><circle r="204" fill="url(#glow)"/><circle r="178" fill="none" stroke="#6979ba" stroke-opacity=".35" stroke-dasharray="2 9"/><circle r="162" fill="none" stroke="#8790c2" stroke-opacity=".25"/>'
    for j in range(24):
        s+=f'<g transform="rotate({15*j})"><path d="M0 -168V-180" stroke="#7e8ca8" stroke-opacity=".5"/><circle cy="-166" r="1.4" fill="#a9b4d1"/></g>'
    s+='<g class="orbit"><ellipse rx="186" ry="140" fill="none" stroke="url(#accent)" stroke-opacity=".45" transform="rotate(32)"/><circle cx="158" cy="82" r="4" fill="#65f4e2"/><circle cx="-158" cy="-82" r="3" fill="#ad9bff"/></g>'
    s+='<g class="orbit2"><polygon points="'+poly(8,148,100)+'" fill="none" stroke="#68a4ff" opacity=".36"/><polygon points="'+poly(8,137,85)+'" fill="none" stroke="#a78bfa" opacity=".28" transform="rotate(22.5)"/></g>'
    for j in range(12):
        s+=f'<g transform="rotate({30*j})"><path d="M0 -13C-29 -33 -54 -78 0 -137C54 -78 29 -33 0 -13Z" fill="url(#petal)" fill-opacity=".76" stroke="#b6a5fc" stroke-opacity=".55"/><path d="M0 -16C-8 -48 -20 -75 0 -122C20 -75 8 -48 0 -16Z" fill="none" stroke="#d5cfff" stroke-opacity=".35"/><path d="M0 -27V-123" stroke="#80e4ec" opacity=".5"/><path d="M0 -56L-20 -78M0 -73L20 -94" stroke="#b4c7e9" opacity=".4"/></g>'
    s+='<polygon points="'+poly(8,55,33)+'" fill="#171e3f" stroke="url(#accent)" stroke-width="2"/><circle r="22" fill="#233b62" stroke="#92e9e8"/><circle class="pulse" r="11" fill="#84eade"/><circle r="4" fill="#f2ffff"/></g>'
    return s
def save(name,s,fa=False):
    s+='</svg>'
    p=OUT/(name+'.svg')
    # Convert typography to vector paths so GitHub does not depend on a visitor's fonts.
    tags=re.findall(r'<text\b[^>]*>.*?</text>',s,flags=re.S)
    if tags:
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            src=Path(d)/'text.svg'; dst=Path(d)/'outlined.svg'
            src.write_text(re.match(r'<svg[^>]+>',s)[0]+''.join(tags)+'</svg>',encoding='utf8')
            subprocess.run(['inkscape',str(src),'--export-text-to-path','--export-plain-svg',f'--export-filename={dst}'],check=True,capture_output=True)
            root=ET.fromstring(dst.read_text())
            shapes=''.join(ET.tostring(n,encoding='unicode') for n in root if n.tag.endswith(('g','path')))
            shapes=re.sub(r'\s+id="[^"]+"','',shapes)
            for tag in tags:s=s.replace(tag,'')
            s=s.replace('</svg>',shapes+'</svg>')
    ET.fromstring(s);p.write_text(s,encoding='utf8')
def hero(fa):
    s=base(1200,390,'فرادا' if fa else 'farada','Farada brand symbol, Persian geometric flower, connected orbits and a dark violet-to-teal visual identity.')
    x=1140 if fa else 60; cx=270 if fa else 930
    s+=f'<ellipse cx="{cx}" cy="200" rx="365" ry="250" fill="url(#glow)"/><ellipse cx="{cx+70}" cy="240" rx="255" ry="170" fill="url(#aqua)"/>'
    s+=f'<g transform="translate({cx} 194)"><g opacity=".72">{flower()}</g><circle r="119" fill="#080c1c" stroke="#5c76b8" stroke-opacity=".65"/><circle r="110" fill="none" stroke="url(#accent)" stroke-opacity=".25" stroke-dasharray="2 7"/><g transform="scale(.77)">{brand_mark()}</g></g>'
    for j in range(7):
        xx=cx+(-1 if j%2 else 1)*(180+j*12); yy=40+j*50
        s+=f'<circle cx="{xx}" cy="{yy}" r="2" fill="#88d6e2" opacity=".5"/>'
    s+=f'<rect x="{x-52 if fa else x}" y="47" width="52" height="4" rx="2" fill="url(#accent)"/>'
    s+=t(x,93,'مهندسی نرم‌افزار و محصولات دیجیتال' if fa else 'SOFTWARE ENGINEERING & DIGITAL PRODUCTS',17,'#b6a7ff',600,fa)
    s+=t(x,188,'فرادا' if fa else 'farada',82,'#f6f5ff',700,fa)
    s+=t(x,242,'نقطه شروع دیجیتال کسب‌وکار تو' if fa else 'Custom digital solutions. Built with purpose.',26,'#d9e3f7',500,fa)
    s+=t(x,301,'طراحی  /  توسعه  /  رشد دیجیتال' if fa else 'DESIGN   /   BUILD   /   EVOLVE',19,'#75e1d7',600,fa)
    s+=t(x,351,'farada.ir',15,'#a0abc1',500,False,'end' if fa else 'start')
    save('hero-fa' if fa else 'hero',s,fa)
def divan(fa):
    s=base(1200,365,'دیوان فرادا' if fa else 'Farada Divan','An original vector illustration: an open Persian poetry book, woven carpet, arch and blue butterfly.')
    c=265 if fa else 935;x=1140 if fa else 60
    s+=f'<g transform="translate({c} 0)"><ellipse cy="185" rx="270" ry="182" fill="url(#aqua)"/><path d="M-177 258V144Q-177 64 0 19Q177 64 177 144V258" fill="#142d3b" stroke="#6598a6" stroke-width="1.5"/><path d="M-163 258V144Q-163 73 0 32Q163 73 163 144V258" fill="none" stroke="#9cc3bd" opacity=".5"/>'
    for i in range(8):
        y=87+i*19
        s+=f'<path d="M-150 {y}H150" stroke="#63b7c2" opacity=".10"/>'
    s+='<g transform="translate(0 282) scale(1 .38)"><rect x="-222" y="-120" width="444" height="240" rx="8" fill="#773b54" stroke="#b79a9c" stroke-width="3"/><rect x="-211" y="-109" width="422" height="218" rx="5" fill="url(#weave)" stroke="#deb7a0"/><rect x="-190" y="-90" width="380" height="180" rx="4" fill="#155263" stroke="#80c9bc" stroke-width="2"/>'
    for i in range(-5,6):
        for j in (-1,1):
            s+=f'<g transform="translate({i*38} {j*95})"><polygon points="{poly(4,17,8)}" fill="#b78d83" stroke="#f0cdb0"/><circle r="3" fill="#216773"/></g>'
    for i in (-1,1):
        s+=f'<g transform="translate({i*110} 0)"><polygon points="{poly(8,69,40)}" fill="#63384e" stroke="#ddae98" stroke-width="2"/><polygon points="{poly(8,40,22)}" fill="#2c777b" stroke="#d8c2a3"/><circle r="11" fill="#e3ad8d"/></g>'
    s+='</g><ellipse cy="278" rx="177" ry="25" fill="#080c17" opacity=".75"/><path d="M-157 148Q-78 126 0 161Q78 126 157 148L175 253Q86 237 0 270Q-86 237 -175 253Z" fill="#483348" stroke="#946d83" stroke-width="3"/>'
    for i in range(6):
        y=i*2
        s+=f'<path d="M-166 {240+y}Q-75 {226+y} 0 {250+y}Q75 {226+y} 166 {240+y}" fill="none" stroke="#b59b7e" stroke-width="2"/>'
    s+='<path d="M-153 142Q-77 124 0 151V249Q-73 221 -165 237Z" fill="url(#paper)" stroke="#a38b6f"/><path d="M0 151Q76 124 153 142L165 237Q73 221 0 249Z" fill="url(#paper)" stroke="#a38b6f"/><path d="M0 151V249" stroke="#8c7359" stroke-width="2"/><path d="M5 233L12 285L23 272L33 285L21 235Z" fill="#8c4662" stroke="#cf879e"/>'
    for side in (-1,1):
        for j in range(7):
            yy=158+j*10
            s+=f'<path d="M{side*15} {yy+5}Q{side*77} {yy-10} {side*136} {yy-2}" stroke="#6d5a50" stroke-width="1.1" opacity=".68" fill="none"/>'
        for i in range(24):
            xx=side*rng.uniform(14,143); yy=rng.uniform(153,229)
            s+=f'<circle cx="{xx:.1f}" cy="{yy:.1f}" r=".65" fill="#81684a" opacity=".24"/>'
    s+='<g transform="translate(112 96)"><g class="hover">'
    for side,cl in [(-1,'wl'),(1,'wr')]:
        s+=f'<g class="{cl}"><g transform="scale({side} 1)"><path d="M0 0C5 -27 33 -42 49 -26C55 -9 22 9 7 10C34 13 44 40 18 38C4 35 0 17 0 0Z" fill="url(#wing)" stroke="#87b9ff" stroke-width="1"/><path d="M3 3L42 -26M5 6L45 -11M6 11L31 26M9 10L23 35" stroke="#142c65" stroke-width="1.2" fill="none"/><path d="M31 -28L42 -27M26 30L20 35" stroke="#d6ffff" stroke-width="3" stroke-linecap="round"/></g></g>'
    s+='<path d="M0 -8V21M0 -7L-7 -17M0 -7L7 -17" stroke="#a0d6e8" stroke-width="2" stroke-linecap="round"/></g></g></g>'
    s+=t(x,60,'محصول اختصاصی  /  فرهنگ و فناوری' if fa else 'OUR PRODUCT  /  CULTURE × TECHNOLOGY',16,'#78e1d8',600,fa)
    s+=t(x,130,'دیوان فرادا' if fa else 'Farada Divan',46,'#f2f3fb',700,fa)
    s+=t(x,180,'میراث ادبی ایران، در تجربه‌ای تعاملی' if fa else 'Persian poetry, reimagined for the web.',22,'#d2dbed',400,fa)
    for k,(num,label) in enumerate([('495','غزل' if fa else 'GHAZALS'),('4,192','بیت' if fa else 'COUPLETS'),('978','تفسیر' if fa else 'INTERPRETATIONS')]):
        xx=x+(-1 if fa else 1)*k*175
        s+=t(xx,252,num,35,'#a9baff',700,False,'end' if fa else 'start')+t(xx,285,label,14,'#c2cadd',500,fa)
    s+=t(x,333,'faradadivan.ir',15,'#78e1d8',500,False,'end' if fa else 'start')
    save('divan-fa' if fa else 'divan',s,fa)
def pipeline(fa):
    s=base(1200,180,'فرایند توسعه' if fa else 'Delivery lifecycle','Seven sequential project stages from discovery to support.')
    labels=['شناخت','برنامه‌ریزی','طراحی','توسعه','آزمون','استقرار','پشتیبانی'] if fa else ['Discover','Scope','Design','Build','Verify','Deploy','Support']
    for i,l in enumerate(labels):
        x=1100-i*166.666 if fa else 100+i*166.666
        if i<6:
            nx=x+(-166.666 if fa else 166.666)
            s+=f'<path d="M{x} 65H{nx}" stroke="#465579" stroke-width="2"/><path class="flow" d="M{x} 65H{nx}" stroke="url(#accent)" stroke-width="2" fill="none"/>'
        s+=f'<circle cx="{x}" cy="65" r="30" fill="#1b2541" stroke="#687ca9"/><circle cx="{x}" cy="65" r="23" fill="none" stroke="url(#accent)" opacity=".6"/>'
        s+=t(x,72,str(i+1).zfill(2),18,'#e4e6fa',600,False,'middle')+t(x,129,l,18,'#e5e8f6',500,fa,'middle')
    save('pipeline-fa' if fa else 'pipeline',s,fa)
for fa in (False,True):
    hero(fa);divan(fa);pipeline(fa)

(OUT/"brand-mark.svg").write_text(f'<svg xmlns="{NS}" width="236" height="236" viewBox="-118 -118 236 236" role="img"><title>Farada</title><g transform="scale(.9)">{brand_mark()}</g></svg>',encoding="utf8")

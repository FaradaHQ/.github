"""Farada visual system v2. All artwork is vector, generated locally.
Python 3, Inkscape, Inter, Noto Sans Arabic. No network dependencies.
"""
from pathlib import Path
from math import sin,cos,pi
import random,re,subprocess,xml.etree.ElementTree as ET,tempfile
from xml.sax.saxutils import escape
OUT=Path(__file__).resolve().parents[1]/'profile/assets'
OUT.mkdir(exist_ok=True,parents=True)
NS='http://www.w3.org/2000/svg'; ET.register_namespace('',NS)
def T(x,y,s,sz=24,c='#E8EDF8',w=500,fa=False,a=None):
    return f'<text x="{x}" y="{y}" font-size="{sz}" font-family="{"Noto Sans Arabic" if fa else "Inter"}, sans-serif" font-weight="{w}" fill="{c}" text-anchor="{a or ("end" if fa else "start")}">{escape(s)}</text>'
def rect(x,y,w,h,rx=14,fill='#10182c',stroke='#283750',extra=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" {extra}/>'
def line(x,y,X,Y,c='#435574',w=1,extra=''):
    return f'<path d="M{x} {y}L{X} {Y}" fill="none" stroke="{c}" stroke-width="{w}" {extra}/>'
def poly(n,a,b,shift=0):
    return ' '.join(f'{cos(i*pi/n+shift)*(a if i%2==0 else b):.2f},{sin(i*pi/n+shift)*(a if i%2==0 else b):.2f}' for i in range(n*2))
def base(h,title,desc):
    return f'''<svg xmlns="{NS}" xmlns:xlink="http://www.w3.org/1999/xlink" width="1200" height="{h}" viewBox="0 0 1200 {h}" role="img" aria-labelledby="title desc"><title id="title">{escape(title)}</title><desc id="desc">{escape(desc)}</desc><defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#090D1B"/><stop offset=".55" stop-color="#0E1529"/><stop offset="1" stop-color="#071823"/></linearGradient>
    <linearGradient id="accent" x1="0" y1="0" x2="1" y2=".8"><stop stop-color="#AC65FF"/><stop offset=".48" stop-color="#4674FF"/><stop offset="1" stop-color="#18E4D0"/></linearGradient>
    <linearGradient id="brandF" gradientUnits="userSpaceOnUse" x1="490" y1="350" x2="590" y2="860"><stop stop-color="#922EF8"/><stop offset=".28" stop-color="#4A39F9"/><stop offset=".53" stop-color="#147DFF"/><stop offset=".78" stop-color="#00C8E6"/><stop offset="1" stop-color="#00F5BD"/></linearGradient>
    <linearGradient id="glass" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#293558"/><stop offset=".27" stop-color="#152139"/><stop offset=".76" stop-color="#0B1326"/><stop offset="1" stop-color="#0D3442"/></linearGradient>
    <linearGradient id="panel" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#151D34"/><stop offset="1" stop-color="#0B1527"/></linearGradient>
    <linearGradient id="plate" x2=".8" y2="1"><stop stop-color="#9BA7DA"/><stop offset=".17" stop-color="#465177"/><stop offset=".48" stop-color="#182841"/><stop offset="1" stop-color="#13424D"/></linearGradient>
    <radialGradient id="purple"><stop stop-color="#7646E8" stop-opacity=".43"/><stop offset="1" stop-color="#7646E8" stop-opacity="0"/></radialGradient>
    <radialGradient id="cyan"><stop stop-color="#05B8C5" stop-opacity=".29"/><stop offset="1" stop-color="#05B8C5" stop-opacity="0"/></radialGradient>
    <radialGradient id="halo"><stop stop-color="#697FFF" stop-opacity=".13"/><stop offset=".7" stop-color="#4958FF" stop-opacity=".07"/><stop offset="1" stop-color="#4958FF" stop-opacity="0"/></radialGradient>
    <pattern id="micro" width="28" height="28" patternUnits="userSpaceOnUse"><path d="M28 0H0V28" fill="none" stroke="#829ACA" stroke-opacity=".048"/><circle cx="0" cy="0" r="1" fill="#83BFDF" opacity=".13"/></pattern>
    <pattern id="tile" width="64" height="64" patternUnits="userSpaceOnUse"><path d="M32 2L43 21 62 32 43 43 32 62 21 43 2 32 21 21Z M0 0L21 21 M64 0L43 21 M0 64L21 43 M64 64L43 43" fill="none" stroke="#7C9BD8" stroke-opacity=".18" stroke-width=".85"/></pattern>
    <filter id="soft"><feGaussianBlur stdDeviation="10"/></filter>
    <filter id="tinyGlow"><feGaussianBlur stdDeviation="2"/></filter>
    <clipPath id="clip"><rect x="1" y="1" width="1198" height="{h-2}" rx="26"/></clipPath></defs>
    <style>.dash{{stroke-dasharray:5 13;animation:travel 6s linear infinite}}.orbit{{transform-box:fill-box;transform-origin:center;animation:orbit 22s linear infinite}}.orbitSlow{{transform-box:fill-box;transform-origin:center;animation:orbit 46s linear infinite reverse}}.pulse{{animation:pulse 4.5s ease-in-out infinite}}.float{{animation:float 6s ease-in-out infinite}}.spark{{animation:spark 5s ease-in-out infinite}}@keyframes travel{{to{{stroke-dashoffset:-90}}}}@keyframes orbit{{to{{transform:rotate(360deg)}}}}@keyframes pulse{{50%{{opacity:.26}}}}@keyframes float{{50%{{transform:translateY(-7px)}}}}@keyframes spark{{50%{{opacity:.15}}}}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
    <rect x=".5" y=".5" width="1199" height="{h-1}" rx="26" fill="url(#bg)" stroke="#34435C"/><g clip-path="url(#clip)"><rect width="1200" height="{h}" fill="url(#micro)"/>'''
def save(name,s):
    s+='</g></svg>'; p=OUT/(name+'.svg')
    tags=re.findall(r'<text\b[^>]*>.*?</text>',s,flags=re.S)
    if tags:
        with tempfile.TemporaryDirectory() as d:
            a=Path(d)/'text.svg';b=Path(d)/'outline.svg'
            a.write_text(re.match(r'<svg[^>]+>',s)[0]+''.join(tags)+'</svg>',encoding='utf8')
            subprocess.run(['inkscape',str(a),'--export-text-to-path','--export-plain-svg',f'--export-filename={b}'],check=True,capture_output=True)
            root=ET.fromstring(b.read_text())
            shapes=''.join(ET.tostring(n,encoding='unicode') for n in root if n.tag.endswith(('g','path')))
            shapes=re.sub(r'\s+id="[^"]+"','',shapes)
            for tag in tags: s=s.replace(tag,'')
            s=s.replace('</g></svg>',shapes+'</g></svg>')
    ET.fromstring(s);p.write_text(s,encoding='utf8')
def brand(scale=.36):
    return f'<g fill="url(#brandF)" transform="scale({scale}) translate(-670 -620)"><path d="M438 626V493C438 414 498 350 572 350H900Q903 350 899 354L838 420Q815 446 780 446H570Q533 446 533 482V512Q533 538 514 555Z"/><path d="M438 891V741Q438 716 457 696L609 553Q625 539 651 539H825Q829 539 825 543L763 608Q741 635 711 635H576Q541 635 541 669V765Q541 792 522 810L441 891Q438 894 438 891Z"/></g>'
def motif():
    s='<polygon points="'+poly(8,185,132,pi/8)+'" fill="none" stroke="#91B2E9" opacity=".22"/>'
    for j in range(8):
        s+=f'<g transform="rotate({45*j})"><path d="M0 -65Q-34 -95 0 -163Q34 -95 0 -65Z" fill="#5F5AC1" fill-opacity=".09" stroke="#A39BFF" stroke-opacity=".29"/><path d="M0 -70L0 -149M0 -90L-16 -111M0 -105L16 -123" stroke="#5FDBD9" stroke-opacity=".27"/></g>'
    return s
def hero(fa):
    s=base(480,'فرادا' if fa else 'farada','Official brand reference, luminous engineering core and original Persian geometric detail.')
    cx=295 if fa else 905; x=1142 if fa else 58
    s+=f'<ellipse cx="{cx}" cy="220" rx="410" ry="330" fill="url(#purple)"/><ellipse cx="{cx+50}" cy="350" rx="320" ry="230" fill="url(#cyan)"/><rect x="{cx-230}" y="12" width="460" height="410" fill="url(#tile)" opacity=".30"/>'
    # Subtle technical perspective floor behind floating core.
    s+=f'<g transform="translate({cx} 330)"><ellipse rx="235" ry="69" fill="#070B17" opacity=".6"/><ellipse rx="190" ry="48" fill="#4657E7" opacity=".12" filter="url(#soft)"/>'
    for k in range(5):
        r=54+k*38
        s+=f'<ellipse rx="{r}" ry="{r*.28:.1f}" fill="none" stroke="#6B95CC" stroke-opacity=".17"/>'
    for j in range(-4,5):
        s+=f'<path d="M{j*11} -154L{j*56} 80" stroke="#5E7CB0" stroke-opacity=".15"/>'
    s+='</g>'
    s+=f'<g transform="translate({cx} 215)"><circle r="206" fill="url(#halo)"/>{motif()}<circle r="179" fill="none" stroke="#6377BC" opacity=".47" stroke-dasharray="2 9"/><g class="orbitSlow"><circle r="183" fill="none" stroke="#677BC5" opacity=".25"/><path d="M-183 0A183 183 0 0 1 0 -183" stroke="url(#accent)" stroke-width="2.2" fill="none"/><circle cy="-183" r="4" fill="#B89AFF"/><path d="M183 0A183 183 0 0 1 0 183" stroke="#3CE8D5" stroke-width="1.4" fill="none"/></g><g class="orbit"><ellipse rx="208" ry="110" transform="rotate(-29)" fill="none" stroke="#79B5F6" opacity=".28"/><circle cx="183" cy="-101" r="4.5" fill="#68F7EC"/><circle cx="-183" cy="101" r="2.8" fill="#9E88FF"/></g>'
    # Layered bevels, luminous edge, inner glass.
    s+='<g class="float"><path d="M-119 -101Q-119 -125 -95 -125H101Q125 -125 125 -101V95Q125 119 101 119H-95Q-119 119 -119 95Z" fill="#070C1D" transform="translate(8 14)" stroke="#283455" stroke-width="2"/><rect x="-127" y="-129" width="254" height="258" rx="47" fill="url(#plate)" stroke="#6A78A9"/><rect x="-122" y="-124" width="244" height="248" rx="43" fill="url(#glass)" stroke="#6E80C7" stroke-opacity=".66"/><rect x="-111" y="-113" width="222" height="226" rx="35" fill="#0B1125" stroke="#5373BB" stroke-opacity=".46"/><path d="M-107 -66V-84Q-107 -109 -82 -109H-29M107 60V84Q107 109 82 109H29" stroke="url(#accent)" stroke-width="2" stroke-linecap="round" fill="none"/><ellipse rx="104" ry="105" fill="url(#purple)" opacity=".28"/><ellipse cx="18" cy="49" rx="83" ry="67" fill="url(#cyan)" opacity=".35"/><g opacity=".34" filter="url(#soft)">'+brand(.33)+'</g>'+brand(.33)+'</g></g>'
    rng=random.Random(52)
    for j in range(42):
        xx=cx+rng.uniform(-245,245);yy=rng.uniform(20,400)
        if abs(xx-cx)>143:s+=f'<circle cx="{xx:.1f}" cy="{yy:.1f}" r="{rng.uniform(.7,2):.1f}" fill="{["#927CF9","#59DCDA","#7792D6"][j%3]}" opacity=".6" class="spark" style="animation-delay:-{j%5}s"/>'
    s+=T(x,67,'استودیوی فناوری و نرم‌افزار' if fa else 'INDEPENDENT TECHNOLOGY STUDIO',18,'#A7A9CF',600,fa)
    s+=f'<rect x="{x-54 if fa else x}" y="87" width="54" height="4" rx="2" fill="url(#accent)"/>'
    s+=T(x,184,'فرادا' if fa else 'farada',90,'#F4F6FF',700,fa)
    s+=T(x,241,'نقطه شروع دیجیتال کسب‌وکار تو' if fa else 'Engineering digital experiences.',29,'#E8EDF9',600,fa)
    s+=T(x,283,'از شناخت مسئله تا ساخت محصول' if fa else 'From real needs to lasting software.',22,'#AAB8D3',400,fa)
    s+=T(x,328,'طراحی  ·  مهندسی  ·  توسعه' if fa else 'DESIGN  /  ENGINEERING  /  DEVELOPMENT',17,'#77E8DB',600,fa)
    # Footer divider and three balanced capabilities.
    s+=rect(28,407,1144,47,14,'#0B1325','#293852')
    labels=['طراحی و تجربه کاربری','مهندسی نرم‌افزار','استقرار و پشتیبانی'] if fa else ['Product & experience','Software engineering','Deployment & support']
    for i,l in enumerate(labels):
        xx=1000-i*400 if fa else 200+i*400
        if i<2:s+=line(xx+(-200 if fa else 200),419,xx+(-200 if fa else 200),442,'#33415C')
        s+=T(xx,438,l,17,'#CFDAEF',500,fa,'middle')
    save('hero-fa' if fa else 'hero',s)
def ico(kind,x,y,col='#80DBE8',scale=1):
    paths={'web':'<rect x="-17" y="-13" width="34" height="27" rx="4"/><path d="M-17 -5H17M-10 -9H-8M-4 -9H-2M-7 1L-12 5 -7 9M7 1L12 5 7 9M2 0L-2 10"/>','system':'<rect x="-15" y="-15" width="30" height="30" rx="5"/><path d="M-8 -7H8M-8 0H8M-8 7H4"/><circle cx="10" cy="10" r="5" fill="#16283B"/>','apps':'<rect x="-18" y="-12" width="24" height="19" rx="2"/><path d="M-6 7V13M-14 13H2"/><rect x="7" y="-7" width="12" height="22" rx="3"/><path d="M11 11H15"/>','design':'<path d="M-16 -12L-7 -16 15 6 7 14 -16 -12Z M-5 -10L-12 -3M2 -3L-4 4M9 4L3 10"/><circle cx="12" cy="-11" r="4"/>','growth':'<path d="M-17 13H17M-14 8V1M-5 8V-5M4 8V-1M13 8V-12M-15 -4L-5 -12 4 -7 15 -17M9 -17H15V-11"/>','automation':'<circle r="7"/><path d="M-7 0H-17V-10M7 0H17V10M0 -7V-17M0 7V17"/><circle cx="-17" cy="-12" r="3"/><circle cx="17" cy="12" r="3"/>','shield':'<path d="M0 -17L15 -11V0Q15 12 0 17Q-15 12 -15 0V-11Z M-7 0L-2 5 8 -5"/>','code':'<path d="M-7 -10L-18 0 -7 10M7 -10L18 0 7 10M4 -15L-4 15"/>','db':'<ellipse cy="-11" rx="15" ry="6"/><path d="M-15 -11V11C-15 19 15 19 15 11V-11M-15 0C-15 8 15 8 15 0"/>','deploy':'<path d="M-14 6H14V16H-14Z M-8 11H-5M0 11H3M0 1V-17M-7 -10L0 -17 7 -10"/>'}
    return f'<g transform="translate({x} {y}) scale({scale})" stroke="{col}" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round">{paths[kind]}</g>'
def header(s,fa,heading,sub):
    x=1156 if fa else 44
    s+=T(x,55,heading,33,'#F1F4FF',700,fa)+T(x,90,sub,19,'#A7B5CF',400,fa)
    return s
def services(fa):
    s=base(574,'Capabilities','Six service areas in a balanced modular layout.')
    s=header(s,fa,'راهکارهای فرادا' if fa else 'What we build','طراحی اختصاصی، از مسئله تا محصول' if fa else 'Custom solutions, from the problem to the product')
    data=[('web','Custom web','Websites · CMS','E-commerce · platforms','وب و فروشگاه','وب‌سایت و مدیریت محتوا','فروشگاه و پلتفرم'),('system','Business systems','Custom software · CMS','Dashboards · automation','سامانه‌های کسب‌وکار','نرم‌افزار و پنل اختصاصی','مدیریت و اتوماسیون'),('apps','Apps & 3D','Mobile · desktop','Interactive web experiences','اپلیکیشن و سه‌بعدی','موبایل و دسکتاپ','تجربه تعاملی وب'),('design','Experience & identity','UI/UX · visual identity','Responsive interfaces','تجربه و هویت بصری','رابط و تجربه کاربری','طراحی واکنش‌گرا'),('growth','Digital visibility','SEO · AEO · GEO','Performance optimization','رشد و دیده‌شدن','جستجو و موتورهای پاسخ‌گو','بهینه‌سازی عملکرد'),('automation','Smart integrations','APIs · AI features','Infrastructure · support','یکپارچه‌سازی هوشمند','رابط برنامه‌نویسی و هوش مصنوعی','زیرساخت و پشتیبانی')]
    for i,(ic,en,l1,l2,f,p1,p2) in enumerate(data):
        row=i//3;col=i%3; X=44+(2-col if fa else col)*378; Y=124+row*211
        s+=rect(X,Y,356,190,19,'url(#panel)','#32415E')
        s+=f'<path d="M{X+18} {Y+1}H{X+142}" stroke="url(#accent)" stroke-width="2" opacity=".7"/>'
        ix=X+311 if fa else X+45; tx=X+332 if fa else X+24
        s+=rect(ix-22,Y+16,44,44,12,'#1C2D49','#334A6A')+ico(ic,ix,Y+38,['#B28BFF','#87ACFF','#55E5DE'][col],.75)
        s+=T(tx,Y+94,f if fa else en,25,'#E7EEFC',700,fa)+T(tx,Y+128,p1 if fa else l1,19,'#B2BFD4',400,fa)+T(tx,Y+157,p2 if fa else l2,19,'#B2BFD4',400,fa)
    save('services-fa' if fa else 'services',s)
def techmark(name,x,y):
    g=f'<g transform="translate({x} {y})">'; outside=""
    if name in ('JS','TS'):
        c='#F7DF1E' if name=='JS' else '#3178C6'; g+=rect(-21,-21,42,42,5,c,'none');outside=T(x,y+9,name,23,'#111827' if name=='JS' else '#FFFFFF',700,False,'middle')
    elif name=='React':
        g+='<g fill="none" stroke="#61DAFB" stroke-width="2.2"><ellipse rx="23" ry="8"/><ellipse rx="23" ry="8" transform="rotate(60)"/><ellipse rx="23" ry="8" transform="rotate(120)"/></g><circle r="4" fill="#61DAFB"/>'
    elif name=='Git':
        g+='<rect x="-15" y="-15" width="30" height="30" rx="5" transform="rotate(45)" fill="#F05032"/><path d="M-10 -11L8 7M-1 -2L-1 12" stroke="#FFF" stroke-width="2" fill="none"/><circle cx="-10" cy="-11" r="3" fill="#fff"/><circle cx="-1" cy="-2" r="3" fill="#fff"/><circle cx="8" cy="7" r="3" fill="#fff"/>'
    elif name=='Docker':
        g+='<g fill="#2496ED">'+''.join(f'<rect x="{a*9-18}" y="{b*9-13}" width="7.5" height="7.5" rx="1"/>' for a,b in [(0,1),(1,1),(2,1),(3,1),(1,0),(2,0),(2,-1)])+'<path d="M-23 8H14Q22 8 22 0Q29 1 29 6Q35 5 37 8Q31 16 20 15Q12 25 -5 23Q-21 23 -23 8Z"/></g>'
    elif name=='Tailwind':
        g+='<path d="M-24 -3Q-17 -20 -4 -13Q2 -10 6 -4Q15 5 24 -4Q18 13 5 7Q-2 4 -6 -2Q-15 -11 -24 -3ZM-24 11Q-17 -6 -4 1Q2 4 6 10Q15 19 24 10Q18 27 5 21Q-2 18 -6 12Q-15 3 -24 11Z" fill="#38BDF8" transform="scale(.85) translate(0 -3)"/>'
    elif name=='Vite':
        g+='<path d="M-25 -19L0 26 25 -19 5 -14 -2 -17Z" fill="#746CFF"/><path d="M4 -25L-12 3 0 1 -5 20 16 -11 5 -9 10 -25Z" fill="#FFD62D"/>'
    elif name=='Lua':
        g+='<circle r="19" fill="#3454B4"/><circle cx="12" cy="-12" r="5" fill="#EAF4FF"/><circle cx="22" cy="-22" r="5" fill="#3454B4"/><ellipse rx="27" ry="12" transform="rotate(-45)" stroke="#95B4FF" stroke-dasharray="3 3" fill="none"/>'
    elif name=='Next':
        g+='<circle r="21" fill="#080B11" stroke="#DCDFE9"/><path d="M-8 10V-11L14 15M8 -11V1" fill="none" stroke="#FFF" stroke-width="2.4" stroke-linecap="round"/>'
    elif name=='C#':
        g+=f'<polygon points="{poly(3,24,24,pi/6)}" fill="#7849B8"/>';outside=T(x,y+8,'C#',22,'#FFFFFF',700,False,'middle')
    elif name=='.NET':
        g+=rect(-30,-18,60,36,8,'#512BD4','none');outside=T(x,y+6,'.NET',19,'#FFFFFF',700,False,'middle')
    elif name=='SQL':
        g+=ico('db',0,0,'#E15D55',1.05)
    elif name=='Three':
        g+='<g fill="none" stroke="#E8EFFA" stroke-width="1.6"><path d="M-20 -17L24 -12 1 24Z M-20 -17L2 -14 -8 3 12 5 1 24 M2 -14L12 5 24 -12 M-8 3L1 24"/></g>'
    elif name=='Blender':
        g+='<circle cx="4" cy="7" r="15" fill="#E87D0D"/><circle cx="4" cy="7" r="8" fill="#285B92" stroke="#FFF" stroke-width="3"/><path d="M-25 -2H1L-11 -16M-16 13L-2 5" stroke="#E87D0D" stroke-width="6" fill="none" stroke-linecap="round"/>'
    elif name=='Windows':
        g+='<path d="M-21 -21H-1V-1H-21ZM1 -21H21V-1H1ZM-21 1H-1V21H-21ZM1 1H21V21H1Z" fill="#00ADEF"/>'
    else:
        g+=ico('code',0,0,'#ADBCE6',1)
    return g+'</g>'+outside
def stack(fa):
    s=base(572,'Technology stack','Representative technology marks and engineering domains.')
    s=header(s,fa,'فناوری‌های منتخب' if fa else 'Technology stack','انتخاب فناوری بر اساس نیاز و مقیاس پروژه' if fa else 'Technology selected for the requirements, not the template')
    # Four rows, aligned icon+label chips.
    groups=[('Backend','بک‌اند',[('C#','C#'),('.NET','.NET 10'),('code','ASP.NET'),('SQL','SQL Server')]),('Frontend','فرانت‌اند',[('TS','TypeScript'),('JS','JavaScript'),('React','React'),('Next','Next.js'),('Tailwind','Tailwind'),('Vite','Vite')]),('Interactive','تعاملی و بومی',[('Three','Three.js'),('Blender','Blender'),('Lua','Lua'),('Windows','Windows')]),('Delivery','زیرساخت',[('Git','Git'),('Docker','Docker'),('Windows','IIS / Server'),('code','CI/CD')])]
    for i,(en,fr,items) in enumerate(groups):
        Y=125+i*106
        s+=rect(44,Y,1112,92,15,'url(#panel)','#273650')
        s+=T(1115 if fa else 64,Y+52,fr if fa else en,21,'#C2CFE7',600,fa)
        left=72 if fa else 254; right=944 if fa else 1136
        step=(right-left)/len(items)
        for j,(ic,lab) in enumerate(items):
            xx=left+step*(j+.5)
            s+=techmark(ic,xx,Y+31)+T(xx,Y+76,lab,16,'#DDE8F8',500,False,'middle')
    save('stack-fa' if fa else 'stack',s)
def architecture(fa):
    s=base(467,'Engineering architecture','A conceptual project-dependent engineering architecture with security and quality throughout.')
    s=header(s,fa,'معماری و مهندسی' if fa else 'Engineering architecture','نمای مفهومی؛ قابل تنظیم برای هر پروژه' if fa else 'Conceptual structure · adapted to every project')
    items=[('web','Experience','UI / UX · Web · Apps','تجربه کاربری','وب و اپلیکیشن'),('code','Application','API · services · logic','لایه کاربرد','منطق و سرویس‌ها'),('db','Data','Storage · models','داده','مدل و پایگاه داده'),('deploy','Infrastructure','CI/CD · hosting','زیرساخت','استقرار و نگهداری')]
    for i,(ic,n,sub,fn,fs) in enumerate(items):
        X=44+(3-i if fa else i)*282
        s+=rect(X,136,266,169,17,'url(#panel)','#35476A')
        s+=ico(ic,X+133,174,['#B299FF','#81AEFF','#6AE4D9','#7CCDEB'][i],1.1)
        s+=T(X+133,227,fn if fa else n,24,'#EDF2FF',650,fa,'middle')+T(X+133,262,fs if fa else sub,18,'#AABCD8',400,fa,'middle')
        if i<3:
            a=X if fa else X+266; b=a+(-16 if fa else 16)
            s+=line(a,219,b,219,'#7BAEDB',2)+line(a,219,b,219,'#7CE8D8',2,'class="dash"')
    for i,(ic,n,sub,fn,fs) in enumerate([('shield','Security by design','Access · validation · CSP','امنیت در طراحی','دسترسی و اعتبارسنجی'),('growth','Quality & performance','Testing · observability','کیفیت و عملکرد','آزمون و پایش')]):
        X=44+(1-i if fa else i)*565
        s+=rect(X,335,547,98,15,'#10253A','#295265')+ico(ic,X+510 if fa else X+37,384,'#64E3D3',.9)
        s+=T(X+477 if fa else X+70,374,fn if fa else n,22,'#E0F4F7',650,fa)+T(X+477 if fa else X+70,403,fs if fa else sub,17,'#A3C7D5',400,fa)
    save('architecture-fa' if fa else 'architecture',s)
def divan(fa):
    from divan_art import scene,defs,style
    s=base(538,'دیوان فرادا' if fa else 'Farada Divan','Persian poetry, detailed manuscript, blue butterfly, woven Persian carpet and literary collection counts.')
    # Keep artwork definitions separate from the studio design system.
    ids=re.findall(r'id="([^"]+)"',defs)
    art=defs+style+scene
    for key in ids:
        art=art.replace(f'id="{key}"',f'id="div-{key}"').replace(f'url(#{key})',f'url(#div-{key})').replace(f'href="#{key}"',f'href="#div-{key}"')
    sx=27 if fa else 634; cx=sx+270; x=1144 if fa else 56
    s+=f'<ellipse cx="{cx}" cy="250" rx="322" ry="300" fill="url(#cyan)"/><rect x="{sx+18}" y="20" width="520" height="456" rx="20" fill="url(#tile)" opacity=".32"/>'
    s+=f'<g transform="translate({sx} 62) scale(.96)">{art}</g>'
    s+=T(x,63,'محصول اختصاصی  /  فرهنگ و فناوری' if fa else 'BUILT BY FARADA  /  CULTURE × TECHNOLOGY',17,'#7ADFD7',600,fa)
    s+=T(x,130,'دیوان فرادا' if fa else 'Farada Divan',49,'#F5F1E8',700,fa)
    s+=T(x,177,'ادبیات فارسی در تجربه‌ای تعاملی' if fa else 'Persian poetry, reimagined.',25,'#DCE6F5',500,fa)
    s+=T(x,212,'کتاب سه‌بعدی، فال حافظ و تفسیر غزل' if fa else 'Interactive book, readings & interpretation.',19,'#ADBFD2',400,fa)
    data=[('495','غزل' if fa else 'Ghazals'),('4,192','بیت' if fa else 'Couplets'),('8,384','مصراع' if fa else 'Hemistichs'),('978','تفسیر' if fa else 'Interpretations')]
    for i,(num,lab) in enumerate(data):
        col=i%2; row=i//2; X=(x-244-col*262 if fa else x+col*262); Y=246+row*99
        s+=rect(X,Y,244,88,13,'#111D2B','#324759')
        s+=T(X+122,Y+41,num,31,'#C0B7FF',700,False,'middle')+T(X+122,Y+69,lab,17,'#B3C5D9',500,fa,'middle')
    s+=T(x,479,'faradadivan.ir',20,'#78E1D8',600,False,'end' if fa else 'start')
    save('divan-fa' if fa else 'divan',s)
def lifecycle(fa):
    s=base(270,'Delivery lifecycle','Seven project stages from discovery to support.')
    s=header(s,fa,'مسیر اجرای پروژه' if fa else 'From idea to delivery','هفت مرحله، با خروجی مشخص و قابل ارزیابی' if fa else 'Seven stages with clear, reviewable outcomes')
    labels=['شناخت','برنامه‌ریزی','طراحی','توسعه','آزمون','استقرار','پشتیبانی'] if fa else ['Discover','Scope','Design','Build','Verify','Deploy','Support']
    for i,l in enumerate(labels):
        x=1100-i*166.666 if fa else 100+i*166.666
        if i<6:
            nx=x+(-166.666 if fa else 166.666)
            s+=line(x,159,nx,159,'#34476B',2)+line(x,159,nx,159,'#87CFFD',2,'class="dash"')
        s+=f'<circle cx="{x}" cy="159" r="37" fill="#101E37" stroke="#3E527E"/><circle cx="{x}" cy="159" r="30" fill="none" stroke="url(#accent)" stroke-opacity=".65"/><circle cx="{x}" cy="122" r="2.7" fill="#88E8EC" class="pulse" style="animation-delay:-{i*.4}s"/>'
        s+=T(x,167,str(i+1).zfill(2),23,'#E4EBFC',650,False,'middle')+T(x,228,l,19,'#D4E0F5',600,fa,'middle')
    save('pipeline-fa' if fa else 'pipeline',s)
def endcard(fa):
    s=base(164,'Farada','Brand and contact footer')
    s+='<ellipse cx="1080" cy="80" rx="250" ry="150" fill="url(#cyan)"/><ellipse cx="120" cy="80" rx="230" ry="150" fill="url(#purple)"/>'
    x=1148 if fa else 52; cx=100 if fa else 1100
    s+=f'<g transform="translate({cx} 82)">{brand(.18)}</g>'
    s+=T(x,68,'با هم، آینده دیجیتال را بسازیم' if fa else 'Let’s build what matters.',34,'#F1F5FF',700,fa)+T(x,111,'فرادا  /  farada.ir' if fa else 'farada.ir  /  contact.faradahq@gmail.com',20,'#8DDBD9',500,fa)
    save('contact-fa' if fa else 'contact',s)
if __name__=='__main__':
    for fa in (False,True):
        hero(fa);services(fa);stack(fa);architecture(fa);divan(fa);lifecycle(fa);endcard(fa)

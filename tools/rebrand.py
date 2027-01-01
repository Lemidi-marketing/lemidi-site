#!/usr/bin/env python3
"""Rebranding Lemidi 2026: aplica logotipo, cores, fonte, padrões e Instagram novo em todo o site.
Rodar a partir de um checkout limpo: python3 rebrand.py /caminho/lemidi-site/site"""
import re,sys,os,glob,math,subprocess,shutil
ROOT=sys.argv[1]
NOITE,AZUL,AZCL,PAPEL,TONE,TONE2,LINHA='#0B1526','#4D8DFF','#1769FF','#F6F5F1','#16263D','#101D31','#1C2A40'
T=math.tan(math.radians(24))
L=open(os.path.join(os.path.dirname(__file__),'logo_paths.txt')).read().strip().split('\n')
LET,DOT=L[:6],L[6:]
def logo(letra,ponto=AZUL,vb='63.53 44.47 2034.68 582.56',extra=''):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="lemidi">{extra}<g fill="{letra}">'+''.join(f'<path d="{p}"/>' for p in LET)+f'</g><g fill="{ponto}">'+''.join(f'<path d="{p}"/>' for p in DOT)+'</g></svg>'
def stem(x,y,w,h): return ' '.join(f'{a:.1f},{b:.1f}' for a,b in [(x,y+w*T),(x+w,y),(x+w,y+h),(x,y+h)])
def modH(x,y,k,a,b=None):
    s=f'<polygon fill="{a}" points="{stem(x,y,40*k,98*k)}"/>'
    if b: s+=f'<circle fill="{b}" cx="{x+68.8*k:.1f}" cy="{y+16.8*k:.1f}" r="{17.6*k:.1f}"/>'
    return s
def padraoH(w,h,k,fundo,tom,aceso=None,ponto=None,acesos=(),ox=0,oy=0):
    """grade em fileiras alternadas; acesos = conjunto de (linha,coluna)"""
    cs,rs=175*k,146*k; out=f'<rect width="{w}" height="{h}" fill="{fundo}"/>' if fundo else ''
    r=-1
    while r*rs+oy<h:
        c=-1
        while c*cs<w+cs:
            x=c*cs+(cs/2 if r%2 else 0)+ox; y=r*rs+oy
            on=(r,c) in acesos
            out+=modH(x,y,k,aceso if on else tom,ponto if on else None)
            c+=1
        r+=1
    return out
def padraoI(w,h,fundo,t1,t2,ponto,flip=False):
    s=w/1400
    g=f'<rect width="{w}" height="{h}" fill="{fundo}"/>'
    for x,y,c in [(-190,330,t2),(250,150,t1),(1010,470,t2)]:
        g+=f'<polygon fill="{c}" points="{stem(x*s,y*s,330*s,900*s)}"/>'
    g+=f'<circle fill="{ponto}" cx="{790*s:.1f}" cy="{300*s:.1f}" r="{150*s:.1f}"/>'
    if flip: g=f'<g transform="translate({w} 0) scale(-1 1)">{g}</g>'
    return g
def pI(hastes,circ=None,fundo=None,w=1400,h=875):
    g=f'<rect width="{w}" height="{h}" fill="{fundo}"/>' if fundo else ''
    for x,y,ww,c in hastes: g+=f'<polygon fill="{c}" points="{stem(x,y,ww,h*2)}"/>'
    if circ: g+=f'<circle fill="{circ[3]}" cx="{circ[0]}" cy="{circ[1]}" r="{circ[2]}"/>'
    return g
def svg(w,h,body,par='xMidYMid slice'): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" preserveAspectRatio="{par}">{body}</svg>'
def w(path,txt):
    p=os.path.join(ROOT,path); os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'w').write(txt); return p
def png(src,dst,width):
    subprocess.run(['rsvg-convert','-w',str(width),src,'-o',dst],check=True)

# ---------- arquivos da marca
IMG='assets/img/'
LB,LN=IMG+'lemidi-branco-26b.svg',IMG+'lemidi-noite-26b.svg'
w(LB,logo('#FFFFFF',AZUL)); w(LN,logo(NOITE,AZCL))
# textura da abertura (logotipo branco com pontos azuis, fundo transparente)
tmp='/tmp/_pre.svg'; open(tmp,'w').write(logo('#FFFFFF'))
PRE=IMG+'lemidi-abertura-26b.png'; png(tmp,os.path.join(ROOT,PRE),880)
# ícones: módulo (haste + ponto) para a aba do navegador; logotipo completo para o ícone grande
fav=svg(64,64,f'<rect width="64" height="64" rx="14" fill="{NOITE}"/>'+modH(14,11,.43,'#FFFFFF',AZUL))
open('/tmp/_fav.svg','w').write(fav); png('/tmp/_fav.svg',os.path.join(ROOT,'favicon.png'),192)
w('favicon.svg',fav)
app=logo('#FFFFFF',vb='-400 -700 2961 2071',extra=f'<rect x="-400" y="-700" width="2961" height="2071" fill="{NOITE}"/>')
app=svg(512,512,f'<rect width="512" height="512" fill="{NOITE}"/><g transform="translate(76 204) scale(.177)"><g transform="translate(-63.53 -44.47)"><g fill="#fff">'+''.join(f'<path d="{p}"/>' for p in LET)+f'</g><g fill="{AZUL}">'+''.join(f'<path d="{p}"/>' for p in DOT)+'</g></g></g>')
open('/tmp/_app.svg','w').write(app); png('/tmp/_app.svg',os.path.join(ROOT,'apple-touch-icon.png'),180)
# imagem de compartilhamento 1200x630: padrão I tom sobre tom + logotipo
og=svg(1200,630,pI([(700,330,250,TONE2),(950,170,250,TONE)],(840,190,80,AZUL),NOITE,1200,630)+f'<g transform="translate(90 252) scale(.215)"><g transform="translate(-63.53 -44.47)"><g fill="#fff">'+''.join(f'<path d="{p}"/>' for p in LET)+f'</g><g fill="{AZUL}">'+''.join(f'<path d="{p}"/>' for p in DOT)+'</g></g></g>')
open('/tmp/_og.svg','w').write(og); png('/tmp/_og.svg',os.path.join(ROOT,'og.png'),1200)
# capas de reserva por categoria (quando o navegador não roda o desenho por título): as antigas, com o fundo da marca
CAPV='26b'; caps=['casos','comercial','atendimento','trafego-pago']
for k in caps:
    t=open(os.path.join(ROOT,IMG,'capas',k+'.svg')).read().replace('#050B16',NOITE).replace('#0D1C33',TONE2).replace('#0288D1',AZUL).replace('#6CC4FF','#A9C6FF')
    w(f'{IMG}capas/{k}-{CAPV}.svg',t)
# ladrilhos de padrão H tom sobre tom (rodapé e fundos): escuro e claro
w(IMG+'padrao-h-noite-26b.svg',f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 175 292" width="175" height="292">{modH(0,24,1,TONE)}{modH(87.5,170,1,TONE)}</svg>'.replace('<circle','<circle').replace(f'<polygon fill="{TONE}"',f'<polygon fill="{TONE}"'))
w(IMG+'padrao-h-papel-26b.svg',f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 175 292" width="175" height="292">{modH(0,24,1,"#ECE9E1")}{modH(87.5,170,1,"#ECE9E1")}</svg>')
# faixa de padrão H com acesos (para fundos sem logotipo)
w(IMG+'padrao-h-aceso-26b.svg',svg(1400,584,padraoH(1400,584,1,None,TONE,'#FFFFFF',AZUL,{(0,1),(1,4),(2,6),(3,2),(0,5),(2,3),(3,7)},ox=20,oy=24)))
w(IMG+'padrao-h-faixa-26b.svg',f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1400 292" width="1400" height="292">'+padraoH(1400,292,1,None,TONE,'#FFFFFF',AZUL,{(0,1),(0,5),(1,3),(1,6)},ox=20,oy=24).replace('','')+'</svg>')
w(IMG+'padrao-i-dir-26b.svg',svg(1400,875,pI([(700,420,300,TONE2),(1060,210,300,TONE)],(900,250,105,AZUL)),'xMaxYMid slice'))
w(IMG+'padrao-i-tom-26b.svg',svg(1400,875,pI([(700,420,300,TONE2),(1060,210,300,TONE)]),'xMaxYMid slice'))
w(IMG+'padrao-i-noite-26b.svg',svg(1400,875,padraoI(1400,875,NOITE,TONE,TONE2,AZUL)))

# ---------- trocas de texto nos HTML
HEX={'050B16':'0B1526','0B1626':'0B1526','0D1C33':'101D31','0288D1':'1769FF','6CC4FF':'4D8DFF','0D2F5A':'0B1526','16467A':'16263D',
 '7CC4F0':'4D8DFF','39A9E8':'4D8DFF','0A6CB4':'0F52CC','0279BA':'0F52CC','9FD4F5':'A9C6FF','BFE3F7':'C9DBFF','EAF6FD':'EAF1FF',
 '22324A':'1C2A40','22344C':'1C2A40','3A4C66':'2B3F5E','1C2A3D':'16263D','3D4E66':'2B3F5E','F2F6FA':'FFFFFF',
 '9FB0C3':'9FB0C6','9FB3C9':'9FB0C6','C9D7E6':'C9D3E0','BFD0E3':'C9D3E0','B9CBE0':'C9D3E0',
 'F6F8FB':'F6F5F1','F4F7FB':'F6F5F1','F1F5FA':'EFEDE7','DFE6EF':'DDD9CF','DCE4EE':'DDD9CF','56677D':'55606F','5B6B80':'55606F','5E7088':'55606F'}
RGB={'5,11,22':'11,21,38','11,22,38':'11,21,38','9,18,32':'7,14,26','8,16,30':'7,14,26','3,8,16':'7,14,26','13,30,52':'16,29,49','13,47,90':'11,21,38',
 '108,196,255':'77,141,255','2,136,209':'23,105,255','43,168,240':'77,141,255','34,50,74':'28,42,64','242,246,250':'255,255,255','159,176,195':'159,176,198','246,248,251':'246,245,241'}
MENU=['52,211,208','154,124,255','255,182,72','62,224,143']
FONTS='https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap'
OVR=open(os.path.join(os.path.dirname(__file__),'marca.css')).read()
CAPJS=open(os.path.join(os.path.dirname(__file__),'capas.js')).read()
def conv(s,path):
    claro = 'calculadora' in path or 'o-poder-do-atendimento' in path or 'politica' in path
    hexm=dict(HEX); rgbm=dict(RGB)
    if claro: hexm.update({'0288D1':'1769FF'}); rgbm.update({'2,136,209':'23,105,255'})
    else: hexm.update({'0288D1':'4D8DFF','0A6CB4':'3A78E6','0279BA':'3A78E6','7CC4F0':'A9C6FF'}); rgbm.update({'2,136,209':'77,141,255'})
    # instagram
    s=s.replace('lemidimkt','lemidigroup')
    # fontes
    s=re.sub(r'https://fonts\.googleapis\.com/css2\?family=[^"\']+',FONTS,s)
    s=s.replace("'JetBrains Mono',monospace","Plus Jakarta Sans,sans-serif").replace("'JetBrains Mono'","Plus Jakarta Sans").replace('"JetBrains Mono"',"Plus Jakarta Sans").replace('JetBrains Mono','Plus Jakarta Sans')
    s=s.replace("'Source Serif 4',Georgia,serif","Plus Jakarta Sans,sans-serif").replace("Source Serif 4","Plus Jakarta Sans")
    s=re.sub(r'\bSora\b','Plus Jakarta Sans',s)
    s=re.sub(r'\bInter(?=\s*,\s*(?:system-ui|sans-serif|-apple))','Plus Jakarta Sans',s)
    s=re.sub(r'(px |px/[0-9.]+ )Inter\b',r'\1Plus Jakarta Sans',s)
    # cores de categoria e de item de menu viram o azul da marca
    s=re.sub(r'(<b style="color:)#0288D1(">)',r'\g<1>'+AZCL+r'\2',s,flags=re.I)
    for m in MENU:
        s=s.replace(f'data-c="{m}"','data-c="77,141,255"').replace(f'--c:rgb({m})','--c:rgb(77,141,255)')
    s=s.replace('COL = [[108,196,255],[52,211,208],[154,124,255],[255,182,72],[62,224,143]]','COL = [[77,141,255],[120,168,255],[77,141,255],[170,200,255],[255,255,255]]')
    # hex e rgb
    s=re.sub(r'#([0-9A-Fa-f]{6})\b',lambda m:'#'+hexm.get(m.group(1).upper(),m.group(1)),s)
    for a,b in rgbm.items():
        s=re.sub(r'(rgba?\(\s*)'+a.replace(',',r'\s*,\s*')+r'(?=\s*[,)])',r'\g<1>'+b,s)
        s=s.replace(f'data-c="{a}"',f'data-c="{b}"')
    if not claro:
        s=re.sub(r'(?<![\w-])\.lt[\s.:,][^{}<]*\{[^{}]*\}',lambda m:m.group(0).replace('#4D8DFF','#1769FF'),s)
    # logotipo
    s=s.replace('/assets/img/3871e12d3f6969.png','/'+LB).replace('/assets/img/235431519d1110.png','/'+LN)
    s=s.replace('<img src="/favicon.png" alt="" width="72" height="72">',f'<img src="/{LB}" alt="Lemidi" width="196" height="56" style="width:196px;height:auto">')
    s=s.replace('<link rel="apple-touch-icon" href="/favicon.png">','<link rel="apple-touch-icon" href="/apple-touch-icon.png">')
    s=s.replace('<link rel="icon" type="image/png" href="/favicon.png">','<link rel="icon" type="image/svg+xml" href="/favicon.svg"><link rel="icon" type="image/png" href="/favicon.png">')
    # capas do blog
    for k in caps: s=s.replace(f'/assets/img/capas/{k}.svg',f'/assets/img/capas/{k}-{CAPV}.svg')
    # abertura: textura nova, proporção e cores do líquido
    if 'id="preCv"' in s:
        s=s.replace('/assets/img/b3cb3f54b946f7.webp','/'+PRE)
        s=s.replace('if (img.naturalWidth) RY = RX*img.naturalHeight/img.naturalWidth;','RX = Math.min(150, W*.36); if (img.naturalWidth) RY = RX*img.naturalHeight/img.naturalWidth;')
        for a,b in [("vec3 col=vec3(.020,.043,.086);","vec3 col=vec3(.043,.082,.149);"),("vec3(.02,.13,.30),vec3(.008,.533,.82)","vec3(.06,.14,.36),vec3(.30,.55,1.)"),
                    ("vec3(.012,.663,.957)","vec3(.42,.64,1.)"),("vec3(.49,.80,1.)","vec3(.66,.8,1.)"),("vec3(.075,.12,.18)+smoothstep(.6,1.,r)*vec3(.10,.24,.36)","vec3(.086,.149,.239)+smoothstep(.6,1.,r)*vec3(.03,.06,.12)"),
                    ("col+=vec3(.008,.07,.15)*exp","col+=vec3(.01,.05,.16)*exp"),("col+=vec3(.0,.26,.5)*exp","col+=vec3(.04,.2,.55)*exp"),("col+=vec3(.01,.30,.58)*exp","col+=vec3(.05,.22,.6)*exp")]:
            s=s.replace(a,b)
        s=s.replace("width:150px;height:auto;transform:translate(-50%,-50%);opacity:0","width:260px;height:auto;transform:translate(-50%,-50%);opacity:0")
    s=re.sub(r'<script id="capas-26">.*?</script>\n?','',s,flags=re.S)
    if 'class="pc"' in s or 'class="pil post"' in s:
        s=s.replace('</body>',f'<script id="capas-26">{CAPJS}</script>\n</body>',1)
    # camada de ajustes da marca
    s=re.sub(r'<style id="marca-26">.*?</style>','',s,flags=re.S)
    extra=''
    if 'calculadora' in path: extra='body{background:#F6F5F1 url(/assets/img/padrao-h-papel-26b.svg) 50% 0/131px auto}'
    if path.endswith('404.html'): extra='body{background:#0B1526 url(/assets/img/padrao-i-tom-26b.svg) 100% 50%/auto 100% no-repeat}'
    s=s.replace('</head>',f'<style id="marca-26">{OVR}{extra}</style>\n</head>',1)
    s=re.sub(r'<html(\s|>)',lambda m:f'<html data-marca="{"claro" if claro else "noite"}"'+m.group(1),s,count=1) if '<html data-marca=' not in s else s
    return s
n=0
for f in glob.glob(os.path.join(ROOT,'**/*.html'),recursive=True):
    a=open(f).read(); b=conv(a,f)
    if a!=b: open(f,'w').write(b); n+=1
print('arquivos alterados:',n)

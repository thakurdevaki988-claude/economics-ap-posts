import html,math
INK='#15181f'
def esc(s): return html.escape(str(s),quote=False).replace("'", "’")
def face(ex='happy',s=1.0,stroke=INK):
    """eyes/mouth centred on 0,0 for a radius-46 head"""
    a=f'fill="none" stroke="{stroke}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"'
    dot=lambda x,y,r=6:f'<circle cx="{x}" cy="{y}" r="{r}" fill="{stroke}"/>'
    p=lambda d:f'<path d="{d}" {a}/>'
    F={
    'happy':dot(-16,-8)+dot(16,-8)+p('M-18 12q18 20 36 0'),
    'sad':dot(-16,-6)+dot(16,-6)+p('M-14 24q14 -14 28 0'),
    'cry':p('M-24 -8h14M10 -8h14M-14 24q14 -14 28 0')+'<path d="M19 2q9 14 0 17q-9 -3 0 -17z" fill="#1f8fff"/>',
    'dead':p('M-24 -16l14 14M-10 -16l-14 14M10 -16l14 14M24 -16l-14 14M-14 20h28'),
    'smug':p('M-26 -14l16 4M10 -10l16 -4')+dot(-15,-2,5)+dot(17,-2,5)+p('M-8 18q16 8 24 -6'),
    'shades':f'<path d="M-34 -14H34M-30 -14h24v10a8 8 0 0 1-8 8h-8a8 8 0 0 1-8-8zM6 -14h24v10a8 8 0 0 1-8 8h-8a8 8 0 0 1-8-8z" fill="{stroke}" stroke="{stroke}" stroke-width="5"/>'+p('M-12 20q14 10 24-2'),
    'shock':f'<circle cx="-16" cy="-8" r="10" fill="#fff" stroke="{stroke}" stroke-width="4"/><circle cx="16" cy="-8" r="10" fill="#fff" stroke="{stroke}" stroke-width="4"/>'+dot(-16,-8,4)+dot(16,-8,4)+f'<ellipse cx="0" cy="21" rx="8" ry="10" fill="{stroke}"/>',
    'tired':p('M-26 -8h16M10 -8h16M-10 18h20')+p('M-24 2q6 5 12 0M12 2q6 5 12 0').replace('stroke-width="6"','stroke-width="3"'),
    'angry':p('M-28 -18l18 8M28 -18l-18 8M-14 22q14 -12 28 0')+dot(-15,-2)+dot(15,-2),
    'side':f'<circle cx="-16" cy="-6" r="11" fill="#fff" stroke="{stroke}" stroke-width="4"/><circle cx="16" cy="-6" r="11" fill="#fff" stroke="{stroke}" stroke-width="4"/>'+dot(-10,-5,5)+dot(22,-5,5)+p('M-10 20h20'),
    'evil':p('M-28 -20l18 9M28 -20l-18 9M-22 10q22 26 44 0z')+dot(-15,-3)+dot(15,-3),
    }
    return f'<g transform="scale({s})">{F[ex]}</g>'
def head(x,y,ex,r=46,fill='#ffd23f'):
    return f'<g transform="translate({x} {y})"><circle r="{r}" fill="{fill}" stroke="{INK}" stroke-width="6"/>{face(ex,r/46)}</g>'
def guy(shape='blob',color='#ffd23f',ex='happy',acc=''):
    """300x300 original character"""
    st=f'stroke="{INK}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"'
    fx,fy,fs=150,150,1.45
    legs=f'<path d="M120 236v44h-14M180 236v44h14" fill="none" {st}/>'
    if shape=='blob': b=legs+f'<path d="M150 50c70 0 100 46 98 106s-34 92-98 92s-96-32-98-92s28-106 98-106z" fill="{color}" {st}/>'
    elif shape=='factory':
        b=legs+f'<path d="M50 248V120l50 -34v34l50 -34v34l50 -34V60h40v188z" fill="{color}" {st}/><path d="M220 44c-14-16 18-22 6-38" fill="none" {st}/>'; fy=182;fs=1.3
    elif shape=='coin': b=legs+f'<circle cx="150" cy="150" r="98" fill="{color}" {st}/><circle cx="150" cy="150" r="80" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="10 9"/>'
    elif shape=='bill': b=legs+f'<rect x="24" y="78" width="252" height="160" rx="12" fill="{color}" {st}/><circle cx="150" cy="158" r="62" fill="#fff" opacity=".45"/><text x="52" y="118" font-size="34" font-weight="800" fill="{INK}">$</text><text x="230" y="226" font-size="34" font-weight="800" fill="{INK}">$</text>'; fy=158;fs=1.15
    elif shape=='tri': b=legs+f'<path d="M150 36L262 244H38Z" fill="{color}" {st}/>'; fy=184;fs=1.25
    elif shape=='paper': b=legs+f'<path d="M66 40h126l44 44v160H66z" fill="{color}" {st}/><path d="M192 40v44h44" fill="none" {st}/><path d="M92 216h118M92 72h70" fill="none" stroke="{INK}" stroke-width="5" opacity=".4"/>'; fy=148;fs=1.3
    elif shape=='bank': b=f'<path d="M34 112L150 40l116 72z" fill="{color}" {st}/><path d="M56 112h188v124H56z" fill="{color}" {st}/><path d="M36 236h228v32H36z" fill="{color}" {st}/><path d="M78 122v104M222 122v104" fill="none" {st}/>'; fy=174;fs=1.15
    elif shape=='ghost': b=f'<path d="M56 262V146c0-66 40-100 94-100s94 34 94 100v116l-32-26l-30 26l-32-26l-32 26l-30-26z" fill="{color}" {st}/>'; fy=140
    elif shape=='pizza': b=legs+f'<path d="M48 78q102 -50 204 0L150 262Z" fill="{color}" {st}/><path d="M48 78q102 -50 204 0l-10 24q-92 -42 -184 0z" fill="#c2712b" {st}/><circle cx="96" cy="128" r="11" fill="#d62f2f"/><circle cx="204" cy="128" r="11" fill="#d62f2f"/><circle cx="150" cy="224" r="10" fill="#d62f2f"/>'; fy=158;fs=1.05
    elif shape=='bar': b=legs+f'<rect x="92" y="34" width="116" height="210" rx="10" fill="{color}" {st}/>'; fy=124;fs=1.1
    elif shape=='cloud': b=f'<path d="M84 214c-66 0-66-84-6-88c4-70 104-82 124-20c62-14 86 108 14 108z" fill="{color}" {st}/>'; fy=156;fs=1.2
    elif shape=='bag': b=legs+f'<path d="M116 82q34 -20 68 0q80 70 72 128q-6 36-106 36t-106-36q-8-58 72-128z" fill="{color}" {st}/><path d="M116 82l-18 -40h104l-18 40z" fill="{color}" {st}/>'; fy=172;fs=1.3
    elif shape=='robot': b=legs+f'<rect x="54" y="70" width="192" height="172" rx="22" fill="{color}" {st}/><path d="M150 70V36" {st}/><circle cx="150" cy="28" r="13" fill="#d62f2f" {st}/>'
    elif shape=='book': b=legs+f'<path d="M58 50h176v196H58q-14 0-14-16V66q0-16 14-16z" fill="{color}" {st}/><path d="M76 50v196" {st}/>'; fx=158;fy=146
    else: raise KeyError(shape)
    A=''
    top={'blob':50,'factory':96,'coin':52,'bill':78,'tri':44,'paper':40,'bank':44,'ghost':46,'pizza':54,'bar':34,'cloud':66,'bag':42,'robot':70,'book':50}[shape]
    for k in acc.split():
        if k=='crown': A+=f'<path d="M104 {top+8}V{top-46}l24 22 22-30 22 30 24-22v54z" fill="#ffd23f" {st}/>'
        if k=='tie': A+=f'<path d="M150 {fy+44}l-12 14 12 40 12-40z" fill="#be123c" stroke="{INK}" stroke-width="5"/>'
        if k=='halo': A+=f'<ellipse cx="150" cy="{top-20}" rx="54" ry="13" fill="none" stroke="#f0a800" stroke-width="9"/>'
        if k=='horns': A+=f'<path d="M100 {top+12}q-22-20-14-44q14 22 38 32zM200 {top+12}q22-20 14-44q-14 22-38 32z" fill="#be123c" {st}/>'
        if k=='tophat': A+=f'<path d="M92 {top+10}h116M112 {top+8}V{top-48}h76v56" fill="{INK}" {st}/>'
        if k=='bandage': A+=f'<g transform="translate(206 {fy-56}) rotate(35)"><rect x="-30" y="-10" width="60" height="20" rx="9" fill="#f5c9a3" stroke="{INK}" stroke-width="4"/></g>'
    return b+f'<g transform="translate({fx} {fy})">{face(ex,fs)}</g>'+A
def svgguy(spec,size=300):
    p=(spec.split('|')+['','','',''])[:4]
    return f'<svg width="{size}" height="{size}" viewBox="-6 -24 312 316" style="flex:none">{guy(p[0] or "blob",p[1] or "#ffd23f",p[2] or "happy",p[3])}</svg>'

# ---------- graphs ----------
B='#1f4fd8';O='#c2410c';R='#be123c';G='#15803d';P='#7c3aed'
C={'B':B,'O':O,'R':R,'G':G,'P':P,'K':INK,'Y':'#ffd23f','L':'#9db7f0'}
def T(x,y,s,size=34,col=INK,anchor='middle',w=700):
    out=''
    for i,l in enumerate(str(s).split('\n')):
        out+=f'<text x="{x}" y="{y+i*size*1.15:.0f}" fill="{col}" font-size="{size}" font-weight="{w}" text-anchor="{anchor}">{esc(l)}</text>'
    return out
def ln(x1,y1,x2,y2,col=INK,w=9,dash=''):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>'
def arrow(x1,y1,x2,y2,col=INK,w=8):
    a=math.atan2(y2-y1,x2-x1);h=26
    q=[(x2-h*math.cos(a+s),y2-h*math.sin(a+s)) for s in(.5,-.5)]
    return ln(x1,y1,x2,y2,col,w)+f'<path d="M{q[0][0]:.0f} {q[0][1]:.0f}L{x2} {y2}L{q[1][0]:.0f} {q[1][1]:.0f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def say(x,y,s,tx,ty,size=36):
    L=s.split('\n');w=max(len(l) for l in L)*size*.535+56;h=len(L)*size*1.18+34
    x=max(w/2+12,min(1080-w/2-12,x))
    dx,dy=tx-x,ty-y
    # tail base on box edge
    k=min((w/2)/abs(dx) if dx else 9e9,(h/2)/abs(dy) if dy else 9e9);bx,by=x+dx*k*.86,y+dy*k*.86
    n=math.hypot(dx,dy) or 1;ux,uy=-dy/n*17,dx/n*17
    tail=f'M{bx+ux:.0f} {by+uy:.0f}L{tx} {ty}L{bx-ux:.0f} {by-uy:.0f}Z'
    o=f'<path d="{tail}" fill="#fff" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/><rect x="{x-w/2:.0f}" y="{y-h/2:.0f}" width="{w:.0f}" height="{h:.0f}" rx="28" fill="#fff" stroke="{INK}" stroke-width="6"/><path d="{tail}" fill="#fff"/>'
    return o+T(x,y-h/2+17+size*.92,s,size)
def graph(ops):
    o=''
    for op in ops:
        k,*a=op
        if k=='ax':
            o+=f'<path d="M150 40V720H1010" fill="none" stroke="{INK}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
            yl=a[0].split('\n');o+=T(136 if max(map(len,yl))<=8 else 170,72 if max(map(len,yl))<=8 else 30,a[0],28 if max(map(len,yl))==8 else 32,INK,'end' if max(map(len,yl))<=8 else 'start')
            o+=T(1010,772,a[1],32,INK,'end')
        elif k in'SD':
            dx,lab=a[0],a[1];col=C[a[2]] if len(a)>2 else (O if k=='S' else B)
            y1,y2=(640,200) if k=='S' else (200,640)
            x1,x2=230+dx,890+dx
            if x1<175: t=(175-x1)/(x2-x1);y1+= (y2-y1)*t;x1=175
            lim=min(960,1048-len(lab)*25)
            if x2>lim: t=(x2-lim)/(x2-x1);y2+=(y1-y2)*t;x2=lim
            o+=ln(round(x1),round(y1),round(x2),round(y2),col)+T(round(x2)+14,round(y2)+(8 if k=='S' else 22),lab,40,col,'start')
        elif k=='V': o+=ln(a[0],90,a[0],716,C[a[2]] if len(a)>2 else P)+T(a[0],74,a[1],36,C[a[2]] if len(a)>2 else P)
        elif k=='H': o+=ln(156,a[0],930,a[0],C[a[2]] if len(a)>2 else P)+T(944,a[0]+12,a[1],34,C[a[2]] if len(a)>2 else P,'start')
        elif k=='HD': o+=ln(156,a[0],a[3] if len(a)>3 else 960,a[0],C[a[2]],9,'26 18')+T(960,a[0]-18,a[1],36,C[a[2]],'end')
        elif k=='eq':
            x,y,pl,ql=a
            if pl: o+=ln(156,y,x,y,INK,4,'10 12')+T(136,y+11,pl,32,INK,'end')
            if ql: o+=ln(x,y,x,716,INK,4,'10 12')+T(x,764,ql,34)
        elif k=='face': o+=head(a[0],a[1],a[2],a[3] if len(a)>3 else 46)
        elif k=='gf': o+=f'<g transform="translate({a[0]} {a[1]})">{face(a[2],a[3] if len(a)>3 else 1)}</g>'
        elif k=='say': o+=say(*a)
        elif k=='poly': o+=f'<polygon points="{a[0]}" fill="{C.get(a[1],a[1])}" opacity="{a[2] if len(a)>2 else 1}"/>'
        elif k=='fill': o+=f'<path d="{a[0]}" fill="{C[a[1]]}" opacity=".7"/>'
        elif k=='path': o+=f'<path d="{a[0]}" fill="none" stroke="{C[a[1]]}" stroke-width="9" stroke-linecap="round"/>'+(T(a[3],a[4],a[2],40,C[a[1]],'start') if len(a)>2 else '')
        elif k=='ln': o+=ln(*a[:4],C[a[4]],a[5] if len(a)>5 else 9,a[6] if len(a)>6 else '')
        elif k=='ar': o+=arrow(*a[:4],C[a[4]] if len(a)>4 else INK)
        elif k=='t': o+=T(a[0],a[1],a[2],a[3] if len(a)>3 else 34,C[a[4]] if len(a)>4 else INK,a[5] if len(a)>5 else 'middle')
        elif k=='dot': o+=f'<circle cx="{a[0]}" cy="{a[1]}" r="13" fill="{C[a[2]] if len(a)>2 else INK}"/>'
        else: raise KeyError(k)
    return f'<svg width="1080" height="800" viewBox="0 0 1080 800" font-family="Bricolage Grotesque">{o}</svg>'

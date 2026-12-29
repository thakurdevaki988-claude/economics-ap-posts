from art import *
import re,hashlib
def rich(s):
    s=esc(s); s=re.sub(r'\*(.+?)\*',r'<b>\1</b>',s); return s.replace('\n','<br>')
PAL={ # bg, accent footer, footer text
'blue':('#f3f6fb','#1f4fd8','#fff'),'yellow':('#fff','#ffd23f',INK),'pink':('#fbd5e0','#9d174d','#fff'),'grey':('#e5e7eb',INK,'#fff'),
'dark':('#0f1522','#7dd3fc','#0f1522'),'night':('#1b1730','#c4b5fd','#1b1730'),'green':('#dcf5e3','#14532d','#fff'),'orange':('#ffe8d6','#c2410c','#fff'),'cream':('#fdf6e3','#7f1d1d','#fff'),'teal':('#d5f3f1','#115e59','#fff')}
def page(m,pal,title,body,color=INK,label='Why',zoom=1.3,font='',tsize=62,center=True):
    bg,fc,ft=PAL[pal]
    h=f'<h1 style="font-size:{tsize}px;color:{color}">{rich(title)}</h1>' if title else '<div style="height:40px"></div>'
    return f'''<div class="pg" style="background:{bg};color:{color}">{h}<div id="main" style="{'align-items:center' if center else ''}"><div id="fit" data-z="{zoom}" style="{font}">{body}</div></div>
<div class="ft" style="background:{fc};color:{ft}"><div class="why"><b>{label}:</b> {rich(m['why'])}</div><div class="hd"><span>AP {m['course']}, {'Unit '+str(m['unit']) if m['unit'] else 'exam tips'}</span><span>@economics.ap</span></div></div></div>'''
def pick(m,opts): return opts[int(hashlib.md5(m['key'].encode()).hexdigest(),16)%len(opts)]
def chat(m):
    d=m['d'];o='';col=pick(m,['#c2410c','#1f4fd8','#115e59','#7c3aed','#9d174d'])
    who=None
    for x in d['msgs']:
        k,t=x[0],x[1:]
        if k=='>': o+=f'<div class="b me">{rich(t)}</div>';who=None
        elif k=='-': o+=f'<div class="sys">{rich(t)}</div>';who=None
        else:
            n=''
            if '|' in t: n,t=t.split('|',1)
            o+='<div class="ot">'+(f'<div class="nm" style="color:{col}">{esc(n)}</div>' if n and n!=who else '')+f'<div class="b th">{rich(t)}</div></div>';who=n
    bar=f'<div style="background:{col};color:#fff;padding:20px 56px;display:flex;gap:24px;align-items:center;font-size:30px"><div style="background:#fff;border-radius:50%;width:88px;height:88px;display:flex;align-items:center;justify-content:center;flex:none">{svgguy(d["pic"],76)}</div><div><b style="font-size:40px">{esc(d["name"])}</b><br>{esc(d["sub"])}</div></div>'
    s=page(m,pick(m,['yellow','blue','green']),m['title'],f'<div style="padding:0 56px;display:flex;flex-direction:column;gap:14px;font-size:40px;line-height:1.2;font-weight:500">{o}</div>',zoom=1.18)
    s=s.replace('<div class="pg" style="background:#f3f6fb','<div class="pg" style="background:#fff').replace('<div class="pg" style="background:#dcf5e3','<div class="pg" style="background:#fff')
    return s.replace('<div id="main" style="','<div style="margin-top:-8px">'+bar+'</div><div id="main" style="background:#e3eaf6;',1)
def graphp(m): return page(m,pick(m,['blue','cream','teal','orange']),m['title'],graph(m['d']['ops']),zoom=1)
def dating(m):
    d=m['d'];sky=pick(m,['#7dd3fc','#fcd34d','#c4b5fd','#86efac','#fda4af'])
    c=''.join(f'<div class="card"><div style="font-size:30px;color:#9d174d;font-weight:700">{esc(a)}</div><div style="font-size:42px;font-weight:700;line-height:1.15">{rich(b)}</div></div>' for a,b in d['cards'])
    b=f'<div style="padding:0 56px;display:flex;flex-direction:column;gap:18px"><div style="background:{sky};border-radius:32px;height:360px;position:relative;overflow:hidden"><div style="position:absolute;right:70px;bottom:-14px">{svgguy(d["pic"],350)}</div><div style="position:absolute;left:28px;bottom:28px;background:{INK};color:#fff;border-radius:20px;padding:14px 26px;font-size:30px;max-width:480px"><b style="font-size:50px;line-height:1.05">{esc(d["name"])}</b><br>{esc(d["sub"])}</div></div>{c}</div>'
    return page(m,'pink',m['title'],b,label='Translation',zoom=1.12)
def frq(m):
    d=m['d']
    ans=''
    for t,mark in d['ans']:
        mk={'ok':'<span class="red">✓ 1</span>','no':'<span class="red">✗ 0</span>','':''}[mark]
        ans+=f'<div style="display:flex;justify-content:space-between;gap:30px;min-height:64px"><span>{rich(t)}</span>{mk}</div>'
    b=f'<div style="margin:0 40px;border:4px solid {INK};background:#fffef7"><div style="background:#fff;border-bottom:4px solid {INK};padding:28px 40px;font-size:36px;font-weight:700;line-height:1.25">{rich(d["q"])}</div><div style="position:relative;padding:14px 44px 30px;font-family:Patrick Hand;font-size:54px;line-height:64px;color:#1b3a8c;min-height:576px;background:repeating-linear-gradient(#fffef7 0 61px,#c9d6ea 61px 64px)">{ans}<div class="red" style="text-align:right;transform:rotate(-2deg);line-height:58px;margin-top:20px">{rich(d["red"])}</div><div style="position:absolute;left:44px;bottom:6px;transform:rotate(-4deg)">{svgguy(d.get("pic") or pick(m,["paper|#fff|tired","blob|#fff|cry","blob|#fff|side","ghost|#fff|sad","book|#fff|dead","coin|#fff|shock"]),200)}</div></div></div>'
    return page(m,'grey',m['title'],b,label='The point',zoom=1.14)
def patch(m):
    d=m['d'];up='<svg width="44" height="44" viewBox="0 0 44 44" style="flex:none"><path d="M22 4L40 24H29V40H15V24H4Z" fill="#7dd3fc"/></svg>';dn=up.replace('M22 4L40 24H29V40H15V24H4Z','M22 40L4 20H15V4H29V20H40Z').replace('#7dd3fc','#fdba74')
    col=lambda n,c,ic,l:f'<div style="flex:1 1 0;background:#1d2536;padding:26px 30px 30px;display:flex;flex-direction:column;gap:14px;font-size:38px;line-height:1.1"><b style="color:{c}">{n}</b>'+''.join(f'<div style="display:flex;gap:16px;align-items:center">{ic}<span>{esc(x)}</span></div>' for x in l)+'</div>'
    b=f'<div style="padding:0 56px;display:flex;flex-direction:column;gap:34px;font-weight:500"><div style="font-size:36px;color:#b6c2d9">THE ECONOMY, patch notes {d["v"]}</div><div style="display:flex;gap:20px">{col("BUFFED","#7dd3fc",up,d["buff"])}{col("NERFED","#fdba74",dn,d["nerf"])}</div><div style="border:3px solid #fda4af;padding:24px 30px 28px"><b style="font-size:36px;color:#fda4af">KNOWN BUG</b><div style="font-size:42px;line-height:1.2">{rich(d["bug"])}</div></div><div style="font-size:40px;line-height:1.25;color:#d5deee"><b style="color:#fff">Dev comment:</b> {rich(d["dev"])}</div></div>'
    return page(m,'dark',f'{m["title"]}',b,color='#fff',label='Read it as',font="font-family:'Chakra Petch'",tsize=68)
def grave(m):
    d=m['d']
    b=f'''<div style="position:relative;width:1080px;height:800px"><svg width="1080" height="800" viewBox="0 0 1080 800" style="position:absolute"><circle cx="905" cy="110" r="66" fill="#fef3c7"/><circle cx="880" cy="96" r="56" fill="#1b1730"/><path d="M0 720q270-50 540-14t540-6v100H0z" fill="#33284f"/><path d="M190 742V310q0-240 350-240t350 240v432z" fill="#a8a4b8" stroke="#0d0a1a" stroke-width="10"/><path d="M216 742V316q0-216 324-216" fill="none" stroke="#c9c6d6" stroke-width="8"/><path d="M150 742h780v44H150z" fill="#8d889f" stroke="#0d0a1a" stroke-width="10"/><g transform="translate(34 560) scale(.62)">{guy(*(d["pic"].split("|")+["","",""])[:4]) if d.get("pic") else ""}</g><g transform="translate(944 640)"><path d="M0 100V30M36 100V44" stroke="#5fae6b" stroke-width="8"/><circle cy="16" r="20" fill="#fda4af"/><circle cx="36" cy="30" r="17" fill="#fcd34d"/></g></svg>
<div style="position:absolute;left:236px;width:608px;top:120px;height:600px;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;gap:18px;color:#1c1830;font-family:'Playfair Display'"><div style="font-size:42px;font-weight:700;letter-spacing:8px">R.I.P.</div><div style="font-size:62px;font-weight:800;line-height:1.02">{rich(d["name"])}</div><div style="font-size:35px;font-weight:700">{rich(d["dates"])}</div><div style="font-size:42px;line-height:1.18;font-weight:700;font-style:italic">{rich(d["text"])}</div></div></div>'''
    return page(m,'night',m['title'],b,color='#fff',label='Cause of death',zoom=1.05)
def receipt(m):
    d=m['d'];r=''.join(f'<div style="display:flex;justify-content:space-between;gap:24px"><span>{esc(a)}</span><b style="white-space:nowrap">{esc(b)}</b></div>' for a,b in d['items'])
    b=f'<div style="width:820px;margin:0 auto;background:#fff;color:{INK};padding:44px 48px 40px;font-family:Space Mono;font-size:35px;line-height:1.25;display:flex;flex-direction:column;gap:15px;box-shadow:0 10px 0 #0002;clip-path:polygon(0 0,100% 0,100% 98%,95% 100%,90% 98%,85% 100%,80% 98%,75% 100%,70% 98%,65% 100%,60% 98%,55% 100%,50% 98%,45% 100%,40% 98%,35% 100%,30% 98%,25% 100%,20% 98%,15% 100%,10% 98%,5% 100%,0 98%)"><div style="text-align:center"><b style="font-size:46px">{esc(d["store"])}</b><br>{esc(d["sub"])}</div><div class="dash"></div>{r}<div class="dash"></div><div style="display:flex;justify-content:space-between;font-size:44px;font-weight:700;gap:20px"><span>TOTAL</span><span style="text-align:right">{esc(d["total"])}</span></div><div class="dash"></div><div style="text-align:center">{rich(d["foot"])}</div></div>'
    return page(m,pick(m,['orange','teal','green','pink']),m['title'],b,zoom=1.12)
def review(m):
    d=m['d'];st=lambda n:'<span style="color:#e08a00;letter-spacing:4px">'+'★'*n+'</span><span style="color:#cfd4dd;letter-spacing:4px">'+'★'*(5-n)+'</span>'
    r=''.join(f'<div class="card" style="border:3px solid #d9dee8"><div style="font-size:38px">{st(n)}</div><div style="font-size:39px;line-height:1.2;font-weight:500">{rich(t)}</div><div style="font-size:29px;color:#5b6475;font-weight:700;margin-top:6px">{esc(w)}</div></div>' for n,w,t in d['rev'])
    b=f'<div style="padding:0 56px;display:flex;flex-direction:column;gap:18px"><div style="display:flex;gap:28px;align-items:center">{svgguy(d["pic"],190)}<div><b style="font-size:50px;line-height:1.05">{esc(d["name"])}</b><div style="font-size:33px">{esc(d["sub"])}</div></div></div>{r}</div>'
    return page(m,pick(m,['yellow','green','orange']),m['title'],b,zoom=1.15)
def missing(m):
    d=m['d']
    b=f'<div style="width:860px;margin:0 auto;background:#fffdf5;color:{INK};border:6px solid {INK};padding:22px 44px 32px;text-align:center;transform:rotate(-1deg);box-shadow:0 12px 0 #0003"><div style="font-size:112px;font-weight:800;line-height:1;letter-spacing:8px;color:#be123c">{esc(d.get("head","MISSING"))}</div><div style="background:{pick(m,["#cfe3ff","#ffe39a","#d9f2dc"])};border:5px solid {INK};margin:14px auto;height:290px;display:flex;align-items:center;justify-content:center">{svgguy(d["pic"],280)}</div><div style="font-size:52px;font-weight:800;line-height:1.05">{esc(d["name"])}</div><div style="font-size:37px;line-height:1.24;font-weight:500;text-align:left;margin-top:14px">{"".join(f"<div><b>{esc(a)}:</b> {rich(t)}</div>" for a,t in d["rows"])}</div></div>'
    return page(m,pick(m,['cream','orange','grey']),m['title'],b,zoom=1.12)
def notif(m):
    d=m['d']
    r=''.join(f'<div style="background:#ffffffe8;color:{INK};border-radius:30px;padding:22px 32px"><div style="display:flex;justify-content:space-between;font-size:28px;color:#4a5264"><b>{esc(a)}</b><span>{esc(w)}</span></div><div style="font-size:41px;line-height:1.18;font-weight:500">{rich(t)}</div></div>' for a,w,t in d['n'])
    s=page(m,'night',m['title'],f'<div style="padding:0 56px;display:flex;flex-direction:column;gap:18px"><div style="text-align:center;color:#fff;line-height:1"><div style="font-size:130px;font-weight:700">{d["time"]}</div><div style="font-size:34px;margin-top:8px">{esc(d["date"])}</div></div>{r}</div>',color='#fff',zoom=1.15)
    return s.replace('background:#1b1730;color:#fff"><h1','background:linear-gradient('+pick(m,['#1b1730,#7a3b69','#0f2742,#3b6f8f','#2a1a4a,#b4533c'])+');color:#fff"><h1',1)
def search(m):
    d=m['d'];ic='<svg width="44" height="44" viewBox="0 0 44 44" style="flex:none"><circle cx="18" cy="18" r="12" fill="none" stroke="#5b6475" stroke-width="5"/><path d="M27 27l12 12" stroke="#5b6475" stroke-width="5" stroke-linecap="round"/></svg>'
    r=''.join(f'<div style="display:flex;gap:26px;align-items:center;padding:17px 0">{ic}<span>{esc(d["q"])} <b>{rich(x)}</b></span></div>' for x in d['s'])
    b=f'<div style="margin:0 56px;background:#fff;color:{INK};border:4px solid {INK};border-radius:44px;padding:26px 40px;font-size:42px;line-height:1.15;font-weight:500"><div style="display:flex;gap:26px;align-items:center;padding-bottom:22px;border-bottom:3px solid #d9dee8">{ic}<span>{esc(d["q"])}<span style="border-right:5px solid #1f4fd8;margin-left:4px">&#8203;</span></span></div>{r}</div><div style="display:flex;justify-content:center;margin-top:20px">{svgguy(d["pic"],250)}</div>'
    return page(m,pick(m,['yellow','teal','blue','pink']),m['title'],b,zoom=1.15)
def doctor(m):
    d=m['d']
    r=''.join(f'<div style="border-bottom:3px solid #d5dde8;padding:15px 0"><div style="font-size:28px;font-weight:700;color:#0f766e">{esc(a).upper()}</div><div style="font-size:41px;line-height:1.17;font-weight:500">{rich(t)}</div></div>' for a,t in d['rows'])
    b=f'<div style="margin:0 56px;background:#fff;border:5px solid {INK};border-radius:22px;padding:22px 40px"><div style="display:flex;gap:26px;align-items:center;border-bottom:5px solid {INK};padding-bottom:10px">{svgguy(d["pic"],180)}<div><div style="font-size:28px;font-weight:700;color:#0f766e">PATIENT</div><div style="font-size:52px;font-weight:800;line-height:1.05">{esc(d["name"])}</div><div style="font-size:33px">{esc(d["sub"])}</div></div></div>{r}</div>'
    return page(m,'teal',m['title'],b,label='Diagnosis',zoom=1.15)
def error(m):
    d=m['d'];bt=''.join(f'<div style="border:4px solid {INK};background:{"#dbe6ff" if i==0 else "#f1f3f7"};padding:14px 30px;font-size:36px;font-weight:700">{esc(x)}</div>' for i,x in enumerate(d['btn']))
    b=f'<div style="margin:0 56px;background:#f7f8fb;border:5px solid {INK};box-shadow:16px 16px 0 {INK}40"><div style="background:#1f4fd8;color:#fff;padding:16px 28px;font-size:36px;font-weight:700;display:flex;justify-content:space-between"><span>{esc(d["win"])}</span><span>✕</span></div><div style="display:flex;gap:32px;padding:44px 40px 24px;align-items:center">{svgguy(d["pic"],230)}<div><div style="font-size:52px;font-weight:800;line-height:1.08">{rich(d["head"])}</div><div style="font-size:39px;line-height:1.24;font-weight:500;margin-top:16px">{rich(d["text"])}</div></div></div><div style="display:flex;gap:20px;justify-content:flex-end;flex-wrap:wrap;padding:20px 40px 40px">{bt}</div></div>'
    return page(m,pick(m,['teal','grey','orange']),m['title'],b,zoom=1.2)
def email(m):
    d=m['d']
    b=f'<div style="margin:0 56px;background:#fff;color:{INK};border:4px solid {INK};border-radius:26px;overflow:hidden"><div style="padding:26px 40px;border-bottom:3px solid #d9dee8;display:flex;gap:26px;align-items:center">{svgguy(d["pic"],130)}<div style="font-size:33px;line-height:1.3"><b>From:</b> {esc(d["from"])}<br><b>To:</b> {esc(d["to"])}</div></div><div style="padding:26px 40px 36px"><div style="font-size:46px;font-weight:800;line-height:1.1;margin-bottom:20px">{esc(d["subj"])}</div><div style="font-size:39px;line-height:1.3;font-weight:500">{rich(d["body"])}</div></div></div>'
    return page(m,pick(m,['blue','yellow','pink','green']),m['title'],b,zoom=1.18)
def news(m):
    d=m['d']
    b=f'''<div style="position:relative;width:1080px;height:790px;background:{pick(m,["#24406e","#5b2348","#1f5a50"])}"><svg width="1080" height="560" viewBox="0 0 1080 560" style="position:absolute;opacity:.25"><path d="M0 420l120-60 110 40 130-160 120 90 140-190 130 120 150-90 180 200" fill="none" stroke="#fff" stroke-width="14"/></svg><div style="position:absolute;left:60px;top:90px">{svgguy(d["pic"],420)}</div><div style="position:absolute;left:510px;top:70px;width:500px;background:#fff;color:{INK};border:6px solid {INK};border-radius:32px;padding:26px 32px;font-size:41px;line-height:1.18;font-weight:700">{rich(d["quote"])}</div><div style="position:absolute;bottom:0;width:1080px"><div style="background:#be123c;color:#fff;font-size:36px;font-weight:800;padding:10px 40px;display:inline-block">BREAKING NEWS</div><div style="background:#fff;color:{INK};padding:18px 40px;font-size:52px;font-weight:800;line-height:1.08">{rich(d["head"])}</div><div style="background:{INK};color:#ffd23f;padding:14px 40px;font-size:32px;font-weight:700">{rich(d["tick"])}</div></div></div>'''
    return page(m,pick(m,['yellow','grey','orange']),m['title'],b,zoom=1)
def pie(m):
    d=m['d'];tot=sum(v for _,v in d['s']);cols=['#1f4fd8','#ffd23f','#be123c','#15803d','#7c3aed'];a=-math.pi/2;o='';lg=''
    for i,(n,v) in enumerate(d['s']):
        b=a+2*math.pi*v/tot;c=cols[i]
        o+=f'<path d="M0 0L{300*math.cos(a):.1f} {300*math.sin(a):.1f}A300 300 0 {int(v/tot>.5)} 1 {300*math.cos(b):.1f} {300*math.sin(b):.1f}Z" fill="{c}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>';a=b
        lg+=f'<div style="display:flex;gap:20px;align-items:center"><span style="width:44px;height:44px;background:{c};border:5px solid {INK};flex:none"></span><span>{rich(n)}</span></div>'
    return page(m,pick(m,['yellow','blue','cream']),m['title'],f'<div style="padding:0 56px;display:flex;flex-direction:column;align-items:center;gap:28px"><svg width="470" height="470" viewBox="-310 -310 620 620">{o}</svg><div style="display:flex;flex-direction:column;gap:14px;font-size:41px;line-height:1.12;font-weight:700;align-self:stretch">{lg}</div></div>',zoom=1.12)
def weather(m):
    d=m['d'];r=''.join(f'<div style="display:flex;align-items:center;gap:28px;background:#ffffff;border-radius:26px;padding:6px 30px;color:{INK}">{svgguy(p,118)}<div style="width:{max(170,max(len(q[0]) for q in d['days'])*21+6)}px;font-size:37px;font-weight:800;flex:none">{esc(a)}</div><div style="font-size:37px;line-height:1.14;font-weight:500">{rich(t)}</div></div>' for a,p,t in d['days'])
    return page(m,pick(m,['blue','teal']),m['title'],f'<div style="padding:0 56px;display:flex;flex-direction:column;gap:16px">{r}</div>',label='Forecast',zoom=1.15).replace('background:#f3f6fb','background:#a9cdf5').replace('background:#d5f3f1','background:#a9cdf5')
def duo(m):
    d=m['d'];c=pick(m,[('#dbe6ff','#ffd9c2'),('#d9f2dc','#e6dcff'),('#fff0b8','#f9cfdb')])
    r=''.join(f'<div style="background:{c[i]};border:5px solid {INK};border-radius:28px;padding:14px 34px;display:flex;gap:30px;align-items:center">{svgguy(p,270)}<div><div style="font-size:35px;font-weight:700;opacity:.75">{esc(a)}</div><div style="font-size:49px;font-weight:800;line-height:1.1">{rich(t)}</div></div></div>' for i,(a,p,t) in enumerate(d['p']))
    return page(m,pick(m,['yellow','grey']),m['title'],f'<div style="padding:0 56px;display:flex;flex-direction:column;gap:26px">{r}</div>',zoom=1.15)
def mcq(m):
    d=m['d'];r=''.join(f'<div style="display:flex;gap:24px;align-items:center;background:{"#ffd23f" if d.get("sel")==i else "#fff"};border:4px solid {INK};border-radius:22px;padding:18px 28px"><b style="border:4px solid {INK};border-radius:50%;width:58px;height:58px;display:flex;align-items:center;justify-content:center;flex:none">{"ABCD"[i]}</b><span>{rich(x)}</span></div>' for i,x in enumerate(d['o']))
    return page(m,pick(m,['blue','cream','green']),m['title'],f'<div style="padding:0 56px;display:flex;flex-direction:column;gap:20px;font-size:41px;line-height:1.17;font-weight:500"><div style="font-weight:700;font-size:43px">{rich(d["q"])}</div>{r}<div style="display:flex;align-items:center;gap:20px;font-weight:700">{svgguy(d["pic"],170)}<span>{rich(d["me"])}</span></div></div>',label='Answer',zoom=1.15)
def court(m):
    d=m['d'];r=''.join(f'<div style="display:flex;gap:24px;border-bottom:3px solid #d8c9a8;padding:16px 0"><b style="width:210px;flex:none;color:#7f1d1d">{esc(a)}</b><span>{rich(t)}</span></div>' for a,t in d['rows'])
    b=f'<div style="margin:0 56px;background:#fffdf5;border:5px double {INK};outline:5px solid {INK};padding:26px 40px;font-size:39px;line-height:1.18;font-weight:500"><div style="display:flex;align-items:center;gap:26px;border-bottom:5px solid {INK};padding-bottom:12px">{svgguy(d["pic"],180)}<div><div style="font-size:30px;font-weight:700">COURT OF ECONOMICS</div><div style="font-family:Playfair Display;font-size:54px;font-weight:800;line-height:1.04">{esc(d["case"])}</div></div></div>{r}</div>'
    return page(m,'cream',m['title'],b,label='Ruling',zoom=1.15)
F=dict(chat=chat,graph=graphp,dating=dating,frq=frq,patch=patch,grave=grave,receipt=receipt,review=review,missing=missing,notif=notif,search=search,doctor=doctor,error=error,email=email,news=news,pie=pie,weather=weather,duo=duo,mcq=mcq,court=court)

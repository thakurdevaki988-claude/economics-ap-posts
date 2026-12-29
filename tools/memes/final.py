import sys,runpy,json,glob,datetime,re
sys.path.insert(0,'.')
import reg,tpl
from collections import Counter
for f in sorted(glob.glob('data/*.py')): runpy.run_path(f)
X={x['key']:x for x in reg.ALL};S=json.load(open('order.json'))
N=dict(zip('scarcity oppcost ppcinside compadv bowedppc sunk mu mup systems income complements substitutes inelastic elastic shortage floor csurplus psurplus doubleshift trade incidence pes supplyshift verbs dmr fixedcost shutdown econprofit lrzero scale mcatc showwork pricedisc natmonopoly barriers mrbelow nash dominant differentiation mrp monopsony hiring minwage leastcost negext posext publicgoods commons gini lumpsum circular gdpcounts gdplimits frictional structural cyclical naturalrate lfpr cpi unexpected realwage realgdp cycle growth adslope adshift mpc spendmult taxmult sticky lras inflgap expfiscal autostab posshock lags moneyfn liquidity bonds reserves moneymult moneydemand ample omo loanable balancesheet srpc lrpc qtm crowding debt humancap supplyside inflexp apprec netexports bop capflows frqchain pacing'.split(),
'''scarcity|opportunity cost|inefficiency inside the PPC|comparative advantage|increasing opportunity cost|sunk cost|diminishing marginal utility|utility maximization, MU per dollar|economic systems|normal and inferior goods|complements|substitutes|inelastic demand|elastic demand and total revenue|binding price ceiling, shortage|binding price floor, surplus|consumer surplus|producer surplus|double shifts, indeterminate price or quantity|international trade and tariffs|tax incidence|price elasticity of supply|determinants of supply|exam: task verbs|diminishing marginal returns|fixed cost|short-run shutdown rule|economic versus accounting profit|long-run entry and zero economic profit|economies and diseconomies of scale|MC crosses ATC at its minimum|exam: showing work|price discrimination|natural monopoly|barriers to entry|marginal revenue below demand|Nash equilibrium|dominant strategy|product differentiation|marginal revenue product, derived demand|monopsony|hiring rule MRP = MRC|minimum wage|least-cost input rule|negative externality|positive externality|public goods and free riders|common resources|Lorenz curve and Gini|lump-sum versus per-unit tax|circular flow|what counts in GDP|limitations of GDP|frictional unemployment|structural unemployment|cyclical unemployment|natural rate of unemployment|labor force and discouraged workers|CPI|unexpected inflation|real versus nominal wages|real versus nominal GDP|business cycle|long-run economic growth|why AD slopes down|determinants of AD|MPC and MPS|spending multiplier|tax multiplier|sticky wages and SRAS|vertical LRAS|inflationary gap|expansionary fiscal policy|automatic stabilizers|positive supply shock|policy lags|functions of money|liquidity|bond prices and interest rates|fractional reserve banking|money multiplier|money demand|ample reserves, administered rates|open-market operations, limited reserves|loanable funds market|bank balance sheet|short-run Phillips curve|long-run Phillips curve|quantity theory of money|crowding out|deficit versus debt|human capital|supply-side policy|expected inflation|currency appreciation|exchange rates and net exports|balance of payments|interest rates and capital flows|exam: linking cause and effect|exam: pacing'''.split('|')))
FN=dict(chat='group chat',graph='curve has feelings',dating='dating profile',frq='graded FRQ',patch='patch notes',grave='tombstone',receipt='receipt',review='star reviews',missing='missing poster',notif='lock screen',search='search bar',doctor='medical chart',error='error window',email='email',news='breaking news',pie='pie chart',weather='weather forecast',duo='two characters',mcq='bad multiple choice',court='court case')
def pl(s): return re.sub(r'\s+',' ',s.replace('*','')).strip()
def alt(x):
    d=x['d'];f=x['fmt'];t=pl(x['title']);j='; '.join
    if f=='chat':
        L=[]
        for m in d['msgs']:
            k,r=m[0],pl(m[1:])
            if k=='>':L.append('You: '+r)
            elif k=='-':L.append('('+r+')')
            elif '|' in r:L.append(r.replace('|',': ',1))
            else:L.append(d['name']+': '+r)
        b=f"Meme chat with {d['name']} ({d['sub']}). "+' / '.join(L)
    elif f=='graph':
        o=d['ops'];ax=[q for q in o if q[0]=='ax'][0]
        cur=[q[2] for q in o if q[0] in 'SDV' and q[2]]+[q[3] for q in o if q[0]=='path' and len(q)>3 and q[3]]+[q[3] for q in o if q[0]=='t' and len(q[3])>1]
        b=f"Meme graph with a yellow face. Vertical axis: {pl(ax[1])}. Horizontal axis: {pl(ax[2])}. Labels: {', '.join(pl(c) for c in cur) or 'bars or line'}. The face says: "+j(pl(q[3]) for q in o if q[0]=='say')
    elif f=='dating': b=f"Meme dating profile for {d['name']}, {d['sub']}. "+' '.join(f"{a}: {pl(c)}" for a,c in d['cards'])
    elif f=='frq': b=f"Meme of a graded exam answer. Question: {pl(d['q'])} Student writes: "+j(pl(a)+({'ok':' (1 point)','no':' (0 points)','':''}[k]) for a,k in d['ans'])+f". Grader: {pl(d['red'])}"
    elif f=='patch': b=f"Meme written as game patch notes. Buffed: {', '.join(d['buff'])}. Nerfed: {', '.join(d['nerf'])}. Known bug: {pl(d['bug'])} Dev comment: {pl(d['dev'])}"
    elif f=='grave': b=f"Meme tombstone at night. R.I.P. {d['name']}, {pl(d['dates'])}. {pl(d['text'])}"
    elif f=='receipt': b=f"Meme receipt from {d['store']}, {d['sub']}. "+j(f"{p.strip()} {q}".strip() for p,q in d['items'])+f". Total: {d['total']}. {pl(d['foot'])}"
    elif f=='review': b=f"Meme star reviews of {d['name']} ({d['sub']}). "+j(f"{n} of 5 from {w}: {pl(t2)}" for n,w,t2 in d['rev'])
    elif f=='missing': b=f"Meme poster: {d.get('head','MISSING')}, {d['name']}. "+' '.join(f"{a}: {pl(c)}." for a,c in d['rows'])
    elif f=='notif': b=f"Meme phone lock screen, {d['time']}, {d['date']}. "+j(f"{a}: {pl(c)}" for a,_,c in d['n'])
    elif f=='search': b=f"Meme search bar with suggestions: "+j(d['q']+' '+s for s in d['s'])
    elif f=='doctor': b=f"Meme medical chart. Patient: {d['name']}, {d['sub']}. "+' '.join(f"{a}: {pl(c)}." for a,c in d['rows'])
    elif f=='error': b=f"Meme error window. {pl(d['head'])}. {pl(d['text'])} Buttons: {', '.join(d['btn'])}"
    elif f=='email': b=f"Meme email from {d['from']} to {d['to']}. Subject: {d['subj']}. {pl(d['body'])}"
    elif f=='news': b=f"Meme news broadcast. Headline: {pl(d['head'])} The character says: {pl(d['quote'])} Ticker: {pl(d['tick'])}"
    elif f=='pie': b="Meme pie chart: "+j(f"{pl(n)} {v}%" for n,v in d['s'])
    elif f=='weather': b="Meme weather forecast. "+j(f"{a}: {pl(c)}" for a,_,c in d['days'])
    elif f=='duo': b="Meme with two characters. "+' '.join(f"{a}: {pl(c)}" for a,_,c in d['p'])
    elif f=='mcq': b=f"Meme multiple choice. {pl(d['q'])} "+' '.join(f"{'ABCD'[i]}: {o}." for i,o in enumerate(d['o']))+f" {pl(d['me'])}"
    elif f=='court': b=f"Meme court case, {d['case']}. "+' '.join(f"{a}: {pl(c)}." for a,c in d['rows'])
    r=f"Title: {t}. {b}. {pl(x['why'])}".replace('..','.').replace('.”.','.”')
    r=re.sub(r'([?!.])\.',r'\1',r)
    return r
T=['07:11','07:41','08:11','12:11','12:41','13:11','19:11','19:41','20:11','20:41'];BL=['morning']*3+['afternoon']*3+['evening']*4
E=[];items=[]
for i,k in enumerate(S):
    x=X[k];id=f'M{i+1:03d}';day=datetime.date(2027,1,1)+datetime.timedelta(i//10)
    tags=f"#ap{x['course'].lower()} #apecon #econmemes "+('#microeconomics' if x['course']=='Micro' else '#macroeconomics')
    E.append(dict(id=id,date=None,course='AP '+x['course'],unit=str(x['unit']) if x['unit'] else 'exam tips',concept=N[x['concept']],format=FN[x['fmt']],hook=pl(x['title']),caption=x['cap'].replace('*','')+'\n\n'+x['q']+'\n\n'+tags,images=[f'images/{id}-1.jpg'],alt_text=[alt(x)],status='approved',published_time=None,instagram_link=None,queue_order=101+i,planned_date=str(day),block=BL[i%10]))
    items.append(dict(id=id+'-1',html=tpl.F[x['fmt']](x)))
json.dump(items,open('items.json','w'));json.dump(E,open('entries.json','w'),ensure_ascii=False,indent=2)
# checks
old=json.load(open('../../log.json'))
err=[]
assert len(E)==200 and len(N)==100 and len(set(N.values()))==100
if len({e['hook'].lower() for e in E+old})!=215:err.append('dup hook')
if len({e['caption'].split(chr(10))[0] for e in E+old})!=215:err.append('dup punch')
last={}
prev='patch notes'
for e in E:
    if e['format']==prev:err.append('fmt '+e['id'])
    prev=e['format'];d=datetime.date.fromisoformat(e['planned_date'])
    if e['concept'] in last and (d-last[e['concept']]).days<10:err.append('gap '+e['id'])
    last[e['concept']]=d
    if len(e['alt_text'][0])>1000:err.append(('alt',e['id'],len(e['alt_text'][0])))
    if len(e['caption'])>2200 :err.append('cap')
    if '*' in e['caption']+e['alt_text'][0]:err.append('star '+e['id'])
print('ERR',err)
for d in range(20):
    D=E[d*10:d*10+10];print(d+1,dict(Counter(e['course'] for e in D)),dict(Counter(e['format'] for e in D).most_common(3)))
print(Counter(e['course'] for e in E),Counter((e['course'],e['unit']) for e in E))

import sys,runpy,random,json,glob
sys.path.insert(0,'.')
import reg
for f in sorted(glob.glob('data/*.py')): runpy.run_path(f)
X={x['key']:x for x in reg.ALL};con=sorted({x['concept'] for x in reg.ALL});assert len(con)==100
co={c:X[c+'A']['course'] for c in con};late={c for c in con if X[c+'A']['late'] or X[c+'B']['late']}
print(len(late),late)
fam=[('ample','omo','bonds','moneydemand'),('inelastic','elastic','incidence','pes'),('spendmult','taxmult','mpc'),('srpc','lrpc','inflexp'),('frictional','structural','cyclical','naturalrate','lfpr'),
('apprec','netexports','capflows','bop'),('csurplus','psurplus'),('nash','dominant'),('reserves','moneymult','balancesheet','liquidity','moneyfn'),('verbs','showwork','frqchain','pacing'),('negext','posext','commons','publicgoods'),('mrp','monopsony','hiring','minwage','leastcost'),('dmr','fixedcost','mcatc','shutdown','scale'),('realgdp','gdpcounts','gdplimits'),('unexpected','realwage','cpi'),('loanable','crowding','debt'),('substitutes','complements','income'),('mu','mup'),('lras','growth','sticky'),('expfiscal','adshift','inflgap','lags','autostab'),('econprofit','lrzero'),('barriers','natmonopoly','mrbelow','pricedisc'),('scarcity','oppcost','sunk','compadv'),('ppcinside','bowedppc'),('shortage','floor'),('supplyside','humancap','growth')]
F={}
for i,g in enumerate(fam):
    for c in g:F.setdefault(c,set()).add(i)
best=None
def cost(o,fl):
    t=0
    A=[X[c+('B' if fl[c] else 'A')] for c in o];Bb=[X[c+('A' if fl[c] else 'B')] for c in o];S=A+Bb
    prev='patch'
    for i,x in enumerate(S):
        if x['fmt']==prev:t+=50
        if i>1 and x['fmt']==S[i-2]['fmt']:t+=1.5
        prev=x['fmt']
    if S[0]['key']!='muA':t+=200
    for d in range(10):
        day=o[d*10:d*10+10];t+=15*abs(sum(co[c]=='Micro' for c in day)-5)
        for i in range(8):
            if co[day[i]]==co[day[i+1]]==co[day[i+2]]:t+=3
        s=set()
        for c in day:
            for g in F.get(c,()):
                if g in s:t+=4
                s.add(g)
            if c in late and d<9: t+=30
        for Y in(S[d*10:d*10+10],S[100+d*10:110+d*10]):
            fs=[y['fmt'] for y in Y]
            for f in set(fs):
                n=fs.count(f);t+=max(0,n-(2 if f!='graph' else 2))*5
    return t
random.seed(4);import math
o=con[:];random.shuffle(o);o.remove('mu');o.insert(0,'mu')
L=[c for c in o if c in late];o=[c for c in o if c not in late];o=o[:90]+L+o[90:]
fl={c:False for c in con};c0=cost(o,fl);T=30
for it in range(160000):
    T=30*(1-it/160000)**2+.05
    if random.random()<.25:
        k=random.choice(con);fl[k]=not fl[k];c1=cost(o,fl)
        if c1<=c0 or random.random()<math.exp((c0-c1)/T):c0=c1
        else:fl[k]=not fl[k]
    else:
        i,j=random.sample(range(100),2);o[i],o[j]=o[j],o[i];c1=cost(o,fl)
        if c1<=c0 or random.random()<math.exp((c0-c1)/T):c0=c1
        else:o[i],o[j]=o[j],o[i]
    if c0<6:break
print('cost',c0)
S=[c+('B' if fl[c] else 'A') for c in o]+[c+('A' if fl[c] else 'B') for c in o]
json.dump(S,open('order.json','w'));print(S[:20])

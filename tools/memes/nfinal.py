import sys,runpy,json,datetime,random,math,re
sys.path.insert(0,'.')
import reg,tpl
src=open('final.py').read()
FNs=src[src.index('FN=dict('):src.index("T=['07:11'")]
exec(FNs)
runpy.run_path('extra/n1.py');runpy.run_path('extra/n2.py')
X=reg.ALL;assert len(X)==60 and len({x['concept'] for x in X})==60
from collections import Counter
print(Counter(x['course'] for x in X),Counter(x['fmt'] for x in X))
def cost(o):
    t=0;prev='chat'
    for i,k in enumerate(o):
        x=X[k]
        if x['fmt']==prev:t+=60
        prev=x['fmt']
        if i>1 and X[o[i-2]]['fmt']==x['fmt']:t+=2
        if x['pin'] and i//20+1!=x['pin']:t+=60
        if i>1 and x['course']==X[o[i-1]]['course']==X[o[i-2]]['course']:t+=3
        if i and x['fam'] and x['fam']==X[o[i-1]]['fam']:t+=5
    if prev=='frq':t+=60
    if X[o[0]]['fmt'] not in('grave','news','doctor','review'):t+=5
    for d in range(3):
        D=[X[k] for k in o[d*20:d*20+20]];t+=8*abs(sum(x['course']=='Micro' for x in D)-10)
        for f,n in Counter(x['fmt'] for x in D).items():t+=6*max(0,n-(4 if f=='graph' else 2))
        for f,n in Counter(x['fam'] for x in D if x['fam']).items():t+=3*max(0,n-2)
    return t
random.seed(2);o=list(range(60));random.shuffle(o);c=cost(o)
for it in range(60000):
    T=20*(1-it/60000)**2+.05;i,j=random.sample(range(60),2);o[i],o[j]=o[j],o[i];n=cost(o)
    if n<=c or random.random()<math.exp((c-n)/T):c=n
    else:o[i],o[j]=o[j],o[i]
    if c==0:break
print('cost',c)
BL=['morning']*7+['afternoon']*6+['evening']*7;E=[];items=[]
for i,k in enumerate(o):
    x=X[k];id=f'N{i+1:03d}';day=datetime.date(2026,12,30)+datetime.timedelta(i//20)
    x['key']=x['concept'];tags=f"#ap{x['course'].lower()} #apecon #econmemes "+('#microeconomics' if x['course']=='Micro' else '#macroeconomics')
    E.append(dict(id=id,date=None,course='AP '+x['course'],unit=str(x['unit']) if x['unit'] else 'exam tips',concept=x['concept'],format=FN[x['fmt']],hook=pl(x['title']),caption=x['cap'].replace('*','')+'\n\n'+x['q']+'\n\n'+tags,images=[f'images/{id}-1.jpg'],alt_text=[alt(x)],status='approved',published_time=None,instagram_link=None,queue_order=16+i,planned_date=str(day),block=BL[i%20]))
    items.append(dict(id=id+'-1',html=tpl.F[x['fmt']](x)))
json.dump(items,open('nitems.json','w'));json.dump(E,open('nentries.json','w'),ensure_ascii=False,indent=2)
old=json.load(open('../../log.json'))
hs=[e['hook'].lower() for e in E+old];ps=[e['caption'].split('\n')[0] for e in E+old]
assert len(set(hs))==len(hs)==275
assert len(set(ps))==275
print('concept clash',{e['concept'] for e in E}&{e['concept'] for e in old})
for a,b in zip([dict(format='group chat')]+E,E+[dict(format='graded FRQ')]):assert a['format']!=b['format'],b
assert all(len(e['alt_text'][0])<=1000 for e in E)

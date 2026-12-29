const {chromium}=require('/opt/node22/lib/node_modules/playwright');const fs=require('fs');
(async()=>{const items=JSON.parse(fs.readFileSync(process.argv[2]));const out=process.argv[3];
const css=`body{margin:0}*{box-sizing:border-box}.pg{width:1080px;height:1350px;display:flex;flex-direction:column;font-family:'Bricolage Grotesque','Noto Sans Symbols2',sans-serif;overflow:hidden}
h1{margin:0;padding:46px 56px 30px;line-height:1.08;font-weight:800;letter-spacing:-1px;flex:none}#main{flex:1 1 0;min-height:0;display:flex;justify-content:center;padding:14px 0 26px}#fit{width:100%;flex:none}#fit>svg{display:block;margin:auto}
.ft{padding:30px 56px 34px;display:flex;flex-direction:column;gap:10px;flex:none}.why{font-size:36px;line-height:1.25;font-weight:500}.hd{font-size:28px;font-weight:700;display:flex;justify-content:space-between}
.b{padding:16px 30px;border-radius:32px;max-width:800px}.me{align-self:flex-end;background:#15181f;color:#fff}.ot{align-self:flex-start}.th{background:#fff;width:fit-content}.nm{font-size:28px;font-weight:700;margin:0 0 4px 30px}.sys{align-self:center;color:#4a5670;font-size:33px;text-align:center}
.card{background:#fff;color:#15181f;border-radius:24px;padding:20px 32px}.red{color:#c81e1e;white-space:nowrap}.dash{border-top:5px dashed #15181f}`;
const b=await chromium.launch();let q=items.slice(),rep=[];
const work=async()=>{const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.setContent(`<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@500;700;800&family=Patrick+Hand&family=Chakra+Petch:wght@500;700&family=Space+Mono:wght@400;700&family=Playfair+Display:ital,wght@0,700;0,800;1,700&display=block"><style>${css}</style><div id=r></div>`,{waitUntil:'networkidle'});
while(q.length){const it=q.shift();const r=await p.evaluate(async h=>{document.getElementById('r').innerHTML=h;await document.fonts.ready;
 for(const f of ['500 30px "Bricolage Grotesque"','800 30px "Bricolage Grotesque"','700 30px "Bricolage Grotesque"','30px "Patrick Hand"','700 30px "Chakra Petch"','500 30px "Chakra Petch"','30px "Space Mono"','700 30px "Space Mono"','800 30px "Playfair Display"','italic 700 30px "Playfair Display"'])await document.fonts.load(f);
 const M=document.getElementById('main'),f=document.getElementById('fit');const cs=getComputedStyle(M);const H=M.clientHeight-parseFloat(cs.paddingTop)-parseFloat(cs.paddingBottom);
 let z=+f.dataset.z;f.style.width='100%';const g=f.firstElementChild;
 const svg=g.tagName==='svg';for(;z>.4;z-=.01){f.style.zoom=z;const r=f.getBoundingClientRect();if(r.height<=H&&(!svg&&!g.style.width.includes('1080')||z<=1.0)){break}}
 const over=[];for(const e of document.querySelectorAll('#r *')){if(e.closest('svg')&&e.tagName!=='text')continue;const r=e.getBoundingClientRect();if(r.width&&(r.right>1081||r.bottom>1351||r.left<-1||r.top<-1))over.push(e.tagName+':'+(e.textContent||'').slice(0,30))}
 const h1=document.querySelector('h1');return {z:+z.toFixed(2),t:h1?Math.round(h1.offsetHeight):0,w:document.querySelector('.why').offsetHeight,over:over.slice(0,3),f:document.fonts.check('800 30px "Bricolage Grotesque"')&&document.fonts.size}},it.html);
 await p.screenshot({path:`${out}/${it.id}.jpg`,type:'jpeg',quality:90});rep.push({id:it.id,...r});}}
await Promise.all([work(),work(),work(),work()]);await b.close();
rep.sort((a,b)=>a.id<b.id?-1:1);console.log('fonts',rep[0].f);for(const r of rep)if(r.z<.8||r.over.length||r.w>150)console.log(JSON.stringify(r));console.log(rep.length,'rendered')})()

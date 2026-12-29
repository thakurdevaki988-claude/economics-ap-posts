const {chromium}=require('/opt/node22/lib/node_modules/playwright');const fs=require('fs'),path=require('path');
(async()=>{const [,,src,out,scale,...only]=process.argv;
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(const f of fs.readdirSync(src).filter(f=>f.endsWith('.html')&&(!only.length||only.includes(f.replace('.html','')))).sort()){
 let h=fs.readFileSync(path.join(src,f),'utf8').replace(/<script[\s\S]*?<\/script>/g,'').replace(/<\/?(x-dc|helmet)>/g,'');
 await p.setContent(h,{waitUntil:'networkidle'});const ok=await p.evaluate(async()=>{await document.fonts.ready;
  const over=[];const W=document.documentElement.scrollWidth,H=document.documentElement.scrollHeight;
  for(const e of document.querySelectorAll('body *')){const r=e.getBoundingClientRect();if(r.right>1081||r.bottom>1351||r.left<-1||r.top<-1)over.push(e.tagName+':'+(e.textContent||'').slice(0,30))}
  return {font:document.fonts.check('700 30px "Bricolage Grotesque"')&&document.fonts.size,W,H,over:over.slice(0,4)}});
 await p.screenshot({path:path.join(out,f.replace('.html','.jpg')),type:'jpeg',quality:93});console.log(f,JSON.stringify(ok));}
await b.close()})()

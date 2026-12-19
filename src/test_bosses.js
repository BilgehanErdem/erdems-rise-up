const {chromium}=require('playwright');const fs=require('fs');const http=require('http');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1000,height:760}});
const errs=[];p.on('pageerror',e=>errs.push(String(e)));
const srv=http.createServer((q,r)=>{let f=q.url==='/'?'/page.html':decodeURIComponent(q.url.split('?')[0]);const fp=path.join(process.cwd(),f);
 if(!fs.existsSync(fp)){r.writeHead(404);return r.end()} r.writeHead(200,{'content-type':f.endsWith('.png')?'image/png':f.endsWith('.mp3')?'audio/mpeg':'text/html; charset=utf-8'});r.end(fs.readFileSync(fp))}).listen(8775);
fs.writeFileSync('page.html','<!doctype html><html><head><meta charset="utf-8"><style>[hidden]{display:none!important}body{margin:0}</style></head><body>'+fs.readFileSync('index.html','utf8')+'</body></html>');
await p.goto('http://localhost:8775/'); await p.waitForSelector('#pick-pinkluna'); await p.click('#pick-pinkluna'); await p.waitForTimeout(500);
await p.evaluate(()=>{ P.max=P.hp=5000; wave=NW; ents=[P]; lock=null; P.x=2470; cam=2300 }); await p.waitForTimeout(1500);
console.log('boss1', await p.evaluate(()=>ents.filter(e=>e.enemy).map(e=>e.char+':'+e.hp).join(',')));
await p.evaluate(()=>{ const B=ents.find(e=>e.boss); B.hp=1; B.state='idle'; B.x=P.x+30; B.y=P.y; P.face=1 });
for(let i=0;i<6;i++){ await p.keyboard.press('k'); await p.waitForTimeout(200) }
await p.waitForTimeout(3200);
console.log('boss2', await p.evaluate(()=>[wave,lock!==null,ents.filter(e=>e.enemy).map(e=>e.char+':'+e.hp).join(','),document.getElementById('over').hidden]));
await p.waitForTimeout(600); await p.locator('#cv').screenshot({path:'shot_amca.png'});
await p.evaluate(()=>{ const B=ents.find(e=>e.boss); B.hp=1; B.state='idle'; B.x=P.x+30; B.y=P.y; P.face=1; P.state='idle' });
for(let i=0;i<6;i++){ await p.keyboard.press('k'); await p.waitForTimeout(200) }
await p.waitForTimeout(1800);
console.log('end', await p.evaluate(()=>[document.getElementById('over').hidden, document.getElementById('overText').textContent]));
console.log('errors',JSON.stringify(errs)); await b.close(); srv.close() })();

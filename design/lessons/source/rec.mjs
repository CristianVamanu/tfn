import { createRequire } from 'node:module'; import fs from 'node:fs'; import * as L from '../ct/lib.mjs'; const { chromium } = createRequire('/')('playwright');
const D='/tmp/claude-0/s/018426793369/scratchpad/vl/'; const dur=JSON.parse(fs.readFileSync(D+'dur.json')); const H='http://127.0.0.1:5678';
for(const d of ['fm','fp']){fs.rmSync(D+d,{recursive:true,force:true});fs.mkdirSync(D+d)}
await L.login(); await L.clean(); for(const x of (await L.api('GET','/data-tables-global')).data??[]) await L.api('DELETE',`/projects/${x.projectId}/data-tables/${x.id}`);
const b=await chromium.launch({args:['--force-device-scale-factor=2','--window-size=1280,720','--hide-scrollbars','--force-color-profile=srgb','--disable-popup-blocking']});
const c=await b.newContext({viewport:null,colorScheme:'dark'}); c.setDefaultTimeout(8000);
await c.route('**/*',r=>/^(https?:\/\/(127\.0\.0\.1|localhost)|data:|blob:)/.test(r.request().url())?r.continue():r.abort()); await c.addInitScript(()=>{try{localStorage.setItem('N8N_THEME','dark')}catch{}});
const p=await c.newPage(); const now=()=>Date.now()/1000; const ev=[]; const log=(k,o={})=>ev.push({t:now(),k,...o}); const w=ms=>new Promise(r=>setTimeout(r,ms));
await p.goto(H+'/signin'); await w(800); await p.locator('input').first().fill('test@example.com'); await p.locator('input[type=password]').fill(process.env.N8N_TEST_PASSWORD); await p.keyboard.press('Enter'); await w(2500); await p.goto(H+'/home/workflows'); await w(1800);
const pend=[]; let castN=0; async function cast(pg,dir,layer){ const s=await c.newCDPSession(pg); let n=0; const pre=castN++; s.on('Page.screencastFrame',f=>{ const name=`${dir}/${pre}_${String(n++).padStart(5,'0')}.jpg`; pend.push(fs.promises.writeFile(D+name,Buffer.from(f.data,'base64'))); ev.push({t:f.metadata.timestamp,k:'frame',layer,name}); s.send('Page.screencastFrameAck',{sessionId:f.sessionId}).catch(()=>{}); }); await s.send('Page.startScreencast',{format:'jpeg',quality:93,maxWidth:2560,maxHeight:1440}); return s; }
let cur={x:700,y:470}, pg=p, ly='main';
const ease=u=>u<.5?4*u*u*u:1-Math.pow(-2*u+2,3)/2;
async function to(x,y,ms){ const a={...cur},d=Math.hypot(x-a.x,y-a.y); ms??=Math.min(900,280+d*.75); const t0=now(); for(;;){ const u=Math.min(1,(now()-t0)*1000/ms),e=ease(u); cur={x:a.x+(x-a.x)*e,y:a.y+(y-a.y)*e}; await pg.mouse.move(cur.x,cur.y); log('cur',{...cur,layer:ly}); if(u>=1)break; await w(12);} }
async function box(l){ await l.waitFor({state:'visible'}); const B=await l.boundingBox(); return B; }
async function hover(l,dx=.5,dy=.5){ const B=await box(l); await to(B.x+B.width*dx,B.y+B.height*dy); return B; }
async function click(l,dx,dy){ await hover(l,dx,dy); await w(90); log('click',{...cur,layer:ly}); await pg.mouse.down(); await w(60); await pg.mouse.up(); }
async function type(t,d=65){ for(const ch of t){ await pg.keyboard.type(ch); await w(d*(.7+Math.random()*.6)); } }
const cam=(x,y,z)=>log('cam',{x,y,z}); const full=()=>cam(640,360,1);
const id=(i)=>p.locator(`[data-test-id=${i}]`).first(); const ndv=(q)=>p.locator('[data-test-id=ndv] '+q);
let t0; const at=async s=>{const r=t0+s-now(); if(r>0) await w(r*1000)};
async function beat(k,fn,tail=.35){ t0=now(); log('beat',{id:k}); await fn(); await at(dur[k]+tail); log('end',{id:k,over:+(now()-t0-dur[k]-tail).toFixed(2)}); }
let pop;
async function openPop(trigger){ const e=c.waitForEvent('page'); await trigger(); pop=await e; await pop.waitForLoadState('domcontentloaded'); await pop.addStyleTag({content:'::-webkit-scrollbar{display:none}'}).catch(()=>{}); {const q=await c.newCDPSession(pop); const {windowId}=await q.send('Browser.getWindowForTarget'); await q.send('Browser.setWindowBounds',{windowId,bounds:{width:760,height:640}}); await w(250); console.log('pop size',JSON.stringify(await pop.evaluate(()=>[innerWidth,innerHeight,devicePixelRatio,document.querySelector('button[type=submit],#submit-btn')?.getBoundingClientRect().bottom])));} await cast(pop,'fp','pop'); }
await cast(p,'fm','main'); await w(400); full();
try{
await beat('b1',async()=>{ await at(3.2); await click(p.getByText('Data tables',{exact:true}).first()); await at(5.4); await click(p.getByRole('button',{name:'Create data table'}).last()); await w(500); cam(640,360,1.45); });
await beat('b2',async()=>{ await type('Enquiries',70); await at(1.35); await click(id('proceed-from-select-button')); await w(500); full(); },.7);
await beat('b3',async()=>{ await click(id('data-table-add-column-trigger-button')); cam(1000,200,1.5); await at(1.75); await type('Name',75); await click(id('data-table-add-column-submit-button')); await w(300); });
await beat('b4',async()=>{ await click(id('data-table-add-column-trigger-button')); await w(250); await type('Message',55); await click(id('data-table-add-column-submit-button')); await w(350); cam(400,160,1.35); await to(520,190); });
await beat('c0',async()=>{ await at(.9); full(); await at(1.9); await click(id('universal-add')); await w(250); cam(300,200,1.6); await at(3.9); await click(p.getByRole('menuitem',{name:'New workflow'})); await w(250); full(); await id('canvas-add-button').waitFor(); },.5);
await w(600);
await beat('c1',async()=>{ await at(.7); cam(660,370,1.35); await at(2.4); await to(720,440); });
await beat('c2',async()=>{ full(); await click(id('canvas-plus-button')); await at(1.6); cam(980,340,1.35); await click(p.getByText('On form submission',{exact:true}).first()); await p.getByPlaceholder('e.g. Contact us').waitFor(); await w(300); full(); });
await beat('c3',async()=>{ cam(640,360,1.35); await click(p.getByPlaceholder('e.g. Contact us'),.3); await at(1.9); await type('Contact us',65); });
await beat('c4',async()=>{ await click(p.getByRole('button',{name:/add form element/i})); cam(640,470,1.35); await click(p.getByPlaceholder('e.g. What is your name?').last(),.3); await type('Name',75); });
await beat('c5',async()=>{ const B=p.getByRole('button',{name:/add form element/i}); await B.scrollIntoViewIfNeeded(); await w(250); await click(B); await w(150); await click(p.getByPlaceholder('e.g. What is your name?').last(),.3); await type('Message',65); });
await beat('c6',async()=>{ full(); await at(1.35); await hover(p.getByRole('button',{name:'Execute step'}).last()); await at(2.1); await openPop(()=>click(p.getByRole('button',{name:'Execute step'}).last())); },.2);
await pop.locator('input[type=text]').first().waitFor(); await w(500);
pg=pop; ly='pop'; cur={x:560,y:420}; log('pop',{on:1});
await beat('c7',async()=>{ const i=pop.locator('input[type=text]'); await at(.9); await click(i.nth(0),.3); await type('Sam Okafor',50); await click(i.nth(1),.3); await type('My boiler stopped working. Can someone ring me?',36); },.2);
await beat('c8',async()=>{ await click(pop.getByRole('button',{name:/submit/i})); await pop.getByText('Form Submitted').waitFor(); await w(900); },.2);
log('pop',{on:0}); await pop.close(); pg=p; ly='main'; cur={x:900,y:420};
await ndv('').getByText('Sam Okafor').first().waitFor(); await beat('c9',async()=>{ await at(.5); cam(1080,200,1.5); await at(1.6); await to(872,248); await at(3); await to(925,262); await at(4.6); await to(1040,330); });
await beat('d1',async()=>{ full(); await click(id('ndv-close-button')); await at(1.6); cam(680,380,1.3); await at(3.9); await click(p.locator('[data-test-id=canvas-handle-plus-wrapper]').first()); await w(200); full(); });
await beat('d2',async()=>{ await w(200); await type('data table',50); await w(350); await click(p.getByText('Permanently save data').first()); await w(500); cam(980,360,1.35); await click(p.getByText('Insert row',{exact:true}).first()); await ndv('[data-test-id=rlc-input]').waitFor(); await w(300); full(); });
await beat('d3',async()=>{ await click(id('rlc-input')); await w(350); await click(p.getByText('Enquiries',{exact:true}).last(),.5); await id('parameter-input-Name').waitFor(); },.5);
async function drag(a,b2){ await hover(a); await w(150); log('click',{...cur,layer:ly}); await p.mouse.down(); log('drag',{on:1}); await to(cur.x+45,cur.y+16,260); const B=await box(b2); await to(B.x+B.width*.42,B.y+B.height*.5,1050); await w(180); await p.mouse.up(); log('drag',{on:0}); }
await beat('d4',async()=>{ await at(1.6); cam(420,270,1.4); await at(2.8); await to(120,150); await at(5.2); await drag(ndv('').getByText('Name',{exact:true}).first(),id('parameter-input-Name')); });
await beat('d5',async()=>{ if(!(await ndv('').getByText('$json.Name').count())) throw new Error('name not mapped'); await drag(ndv('').getByText('Message',{exact:true}).first(),id('parameter-input-Message')); });
await beat('d6',async()=>{ cam(620,470,1.5); await w(300); await to(600,500); });
await beat('d7',async()=>{ full(); await click(id('node-execute-button')); await ndv('').getByText('Node executed').or(p.getByText('Node executed successfully')).first().waitFor(); await w(300); cam(1080,220,1.4); await at(2); await to(1010,270); },.6);
await beat('e1',async()=>{ full(); const k=id('ndv-close-button'); await click(k); await w(500); cam(690,380,1.35); await at(3.1); full(); await click(id('workflow-open-publish-modal-button')); });
await beat('e2',async()=>{ await w(300); cam(640,360,1.3); await click(id('workflow-publish-button')); await at(2.7); await click(p.getByRole('button',{name:'Got it'})); await w(300); full(); });
const wf=(await L.api('GET','/workflows'))[0]; const W=await L.api('GET','/workflows/'+wf.id); const hook=W.nodes.find(n=>n.type.endsWith('formTrigger')).webhookId;
await beat('eb',async()=>{ await at(1.5); cam(640,380,1.3); await at(2.4); const n=p.locator('[data-test-id=canvas-node]').first(); await click(n); await w(70); await p.mouse.down({clickCount:2}); await p.mouse.up({clickCount:2}); await id('radio-button-production').waitFor(); await w(300); cam(640,280,1.45); await at(4.2); await click(id('radio-button-production')); await w(700); const B=await box(p.locator('.webhook-url').first()); await to(B.x+B.width*.75,B.y+B.height+14); },.5);
await p.keyboard.press('Escape'); full(); await w(300);
await openPop(()=>p.evaluate(u=>{window.open(u,'_blank','width=700,height=670')},`http://localhost:5678/form/${hook}`)); await pop.locator('input[type=text]').first().waitFor(); await w(700);
pg=pop; ly='pop'; cur={x:560,y:420}; log('pop',{on:1});
await beat('e3',async()=>{ const i=pop.locator('input[type=text]'); await at(.7); await click(i.nth(0),.3); await type('Priya Shah',50); await click(i.nth(1),.3); await type('Do you service boilers in Leeds?',40); },.2);
await beat('e4',async()=>{ await click(pop.getByRole('button',{name:/submit/i})); await pop.getByText('Form Submitted').waitFor(); await w(500); log('pop',{on:0}); await w(100); pg=p; ly='main'; cur={x:300,y:330}; await click(id('project-home-menu-item')); await p.waitForURL(/home/); await w(450); await click(p.getByText('Data tables',{exact:true}).first()); await p.waitForURL(/datatables/); await w(450); await click(p.getByText('Enquiries',{exact:true}).last()); await p.getByText('Priya Shah').first().waitFor(); },.3);
await pop.close().catch(()=>{});
await beat('e5',async()=>{ cam(420,150,1.5); await at(.6); await to(270,150); await at(2.2); await to(560,215); },1);
}catch(e){ console.log('ERR',ev.filter(x=>x.k==='beat').at(-1)?.id,e.message.slice(0,400)); await p.screenshot({path:D+'err.png'}).catch(()=>{}); }
await w(500); await Promise.all(pend); fs.writeFileSync(D+'ev.json',JSON.stringify(ev)); await b.close();
{const t=(await L.api('GET','/data-tables-global')).data; for(const x of t) console.log('TABLE',x.name,JSON.stringify(await L.api('GET',`/projects/${x.projectId}/data-tables/${x.id}/rows`).catch(e=>e.message)).slice(0,500));} console.log(ev.filter(x=>x.k==='end').map(x=>x.id+':'+x.over).join(' '),'frames',ev.filter(x=>x.k==='frame').length);

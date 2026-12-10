// site.js — checks the published site end to end (store + game.html)
// run:  npx http-server -p 8765 -s -c-1 .   (from the repo root)   then   NODE_PATH=$(npm root -g) node dev/tests/site.js
const {chromium}=require('playwright');const BASE=process.env.BASE||'http://localhost:8768/';
const ok=(c,m)=>{console.log((c?'✓ ':'✗ ')+m);if(!c)process.exitCode=1};
(async()=>{const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:390,height:844},serviceWorkers:'block'});const errs=[],bad=[];
 const pg=async u=>{const p=await ctx.newPage();p.on('pageerror',e=>errs.push(u+': '+e.message));p.on('response',r=>{if(r.status()>=400)bad.push(r.status()+' '+r.url())});await p.goto(BASE+u);await p.waitForTimeout(1200);return p};
 // store: order form
 const s=await pg('index.html');
 await s.locator('#homeGrid [data-add]').first().click();await s.click('#cartBtn',{force:true});await s.waitForTimeout(400);
 ok(!(await s.$('#oPhone'))&&!(await s.$('#oAddr')),'with no prices the cart asks no phone or address');
 ok(!!(await s.$('#oMs'))&&/m\.me\//.test(await s.getAttribute('#oMs','href')),'cart has the Messenger order button');
 await s.evaluate(()=>{const g=document.querySelector('#oGov');g.selectedIndex=2;g.dispatchEvent(new Event('change',{bubbles:true}));g.dispatchEvent(new Event('input',{bubbles:true}))});await s.waitForTimeout(200);const wa=decodeURIComponent(await s.getAttribute('#oWa','href')||'');
 ok(/wa\.me\//.test(wa)&&wa.includes('الجيزة'),'WhatsApp order link carries the toys and the governorate');
 await s.evaluate(()=>{closeAll&&closeAll()}).catch(()=>{});
 await s.evaluate(async()=>{for(let y=0;y<document.body.scrollHeight;y+=700){scrollTo(0,y);await new Promise(r=>setTimeout(r,50))}});await s.waitForTimeout(800);
 ok(await s.evaluate(()=>[...document.images].every(i=>!i.getAttribute('src')||!i.complete||i.naturalWidth>0)),'store images all load');
 ok(await s.evaluate(()=>document.querySelector('#tabN').textContent.trim()!=='٠'&&getComputedStyle(document.querySelector('#tabbar')).display!=='none'),'phone bottom bar shows the cart count');
 ok(await s.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'store has no sideways scroll');
 // game: title, stories, parent gate
 const g=await pg('game.html');
 await g.click('#tPlay',{force:true});await g.waitForTimeout(1500);
 ok(!(await g.evaluate(()=>document.querySelector('#scrim').classList.contains('open'))),'first visit goes straight to playing (no name or gift popup)');
 ok(!(await g.$('.pwa-inst')),'no install banner during play');
 await g.evaluate(()=>{location.hash='';location.reload()});await g.waitForTimeout(1500);
 ok(await g.evaluate(()=>document.querySelectorAll('#toySoc a').length===4),'game shows Nabta\'s four social accounts');
 await g.click('#tPlay',{force:true});await g.waitForTimeout(800);await g.keyboard.press('Escape');await g.waitForTimeout(300);await g.click('[data-tab="toys"]',{force:true});await g.waitForTimeout(500);
 let pops=0;ctx.on('page',()=>pops++);await g.click('#toySoc a[aria-label*="يوتيوب"]',{force:true});await g.waitForTimeout(300);
 ok(await g.evaluate(()=>document.querySelector('#pgate').classList.contains('on'))&&pops===0,'outside links ask a grown-up first');
 ok(await g.evaluate(()=>[...document.images].every(i=>!i.getAttribute('src')||!i.complete||i.naturalWidth>0)),'game images all load');
 ok(!errs.length,'no script errors '+errs.join(' | '));ok(!bad.length,'no missing files '+bad.join(' | '));
 await b.close()})();

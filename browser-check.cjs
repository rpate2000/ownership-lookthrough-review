const { chromium }=require('playwright'), assert=require('node:assert/strict');
(async()=>{ const b=await chromium.launch({...(process.env.CHROMIUM_PATH?{executablePath:process.env.CHROMIUM_PATH}:{}),args:['--no-sandbox']});
for(const width of [320,390,1440]){const p=await b.newPage({viewport:{width,height:900},acceptDownloads:true,reducedMotion:'reduce'});
await p.goto(process.argv[2]||'file://'+__dirname+'/index.html');
const delta=()=>p.locator('#delta').textContent();
const rows=()=>p.locator('#rows').textContent();
assert.match(await delta(),/Baseline/);const base=await rows();
await p.selectOption('#org','8');assert.match(await delta(),/Scope change/);assert.notEqual(await rows(),base);
await p.locator('#age').fill('0');assert.match(await delta(),/Scenario change/);
await p.selectOption('#policy','inclusive');await p.locator('#threshold').fill('10');assert.match(await delta(),/Review threshold/);
const [download]=await Promise.all([p.waitForEvent('download'),p.click('#csv')]);const content=require('fs').readFileSync(await download.path(),'utf8');const rec=content.split('\n').slice(1).map(r=>r.split(','));const cells=await p.locator('#rows tr').evaluateAll(rs=>rs.map(r=>Array.from(r.children,c=>c.innerText)));assert.equal(rec.length,3);for(let i=0;i<3;i++){assert.equal(rec[i][5],cells[i][0]);assert.equal(Number(rec[i][8]).toFixed(2)+'%',cells[i][3]);assert.equal(rec[i][9]==='true',cells[i][4]==='Review');}
await p.locator('#reset').focus();await p.keyboard.press('Enter');assert.match(await delta(),/Reset to baseline/);assert.equal(await rows(),base);
assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true);await p.close();console.log(width+'px: scope + two scenario controls, combined scenario, CSV parity, keyboard reset and no overflow passed');}
await b.close();})().catch(e=>{console.error(e);process.exit(1)});

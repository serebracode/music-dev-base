/* Run: node scripts/smoke.cjs. Requires Playwright and its Chromium,
   or set CHROMIUM to a system Chromium path. No network or audio required. */
const assert=require('node:assert/strict');
const { chromium }=require('playwright');
const { pathToFileURL }=require('node:url');
const path=require('node:path');
(async()=>{
 const browser=await chromium.launch(process.env.CHROMIUM ? {executablePath:process.env.CHROMIUM,args:['--no-sandbox']} : {});
 try{
  const page=await browser.newPage({viewport:{width:1366,height:1050}});
  const errors=[];page.on('pageerror',e=>errors.push(e.message));
  await page.goto(pathToFileURL(path.resolve(__dirname,'../index.html')).href);
  assert.equal(await page.locator('#spec').getAttribute('data-mode'),'paper');
  const node=page.locator('circle[data-node="0"]').last(), old=await node.getAttribute('cy'), b=await node.boundingBox();
  await page.mouse.move(b.x+b.width/2,b.y+b.height/2);await page.mouse.down();await page.mouse.move(b.x+b.width/2+14,b.y+b.height/2-25,{steps:5});await page.mouse.up();
  assert.notEqual(await node.getAttribute('cy'),old);
  await page.getByRole('button',{name:'Play',exact:false}).click();await page.waitForTimeout(360);
  assert.match(await page.locator('#status').innerText(),/RUNNING/);
  assert.equal(await page.getByRole('button',{name:'Play',exact:false}).getAttribute('aria-pressed'),'true');
  await page.getByRole('button',{name:'Stop',exact:false}).click();assert.match(await page.locator('#status').innerText(),/STOPPED/);
  await page.getByRole('button',{name:/Contour phrase/}).click();
  const point=page.locator('circle[data-point="0"]').last();const oldPt=await point.getAttribute('cy');await page.locator('#surface').press('ArrowDown');assert.notEqual(await point.getAttribute('cy'),oldPt);
  await page.getByRole('button',{name:/Step matrix/}).click();
  const steps=()=>page.locator('rect[data-step="1"]').count();const oldStep=await steps();await page.locator('rect[data-step="1"]').first().click();assert.notEqual(await steps(),oldStep);
  await page.getByRole('button',{name:/Resonance monitor/}).click();
  const trace=page.locator('#surface path').first();const d=await trace.getAttribute('d');
  await page.locator('#surface').press('ArrowUp');assert.notEqual(await trace.getAttribute('d'),d);
  for(const [w,h] of [[1366,1050],[768,1024],[390,844]]){
   await page.setViewportSize({width:w,height:h});
   for(const name of [/Patch field/,/Contour phrase/,/Step matrix/,/Resonance monitor/]){
    await page.getByRole('button',{name}).click();
    assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true);
    if(process.env.PREVIEW_DIR)await page.screenshot({path:path.join(process.env.PREVIEW_DIR,w+'-'+(await page.locator('#spec').getAttribute('data-mode'))+'.png')});
   }
  }
  assert.deepEqual(errors,[]);
  console.log('Chromium: route drag, Play/Stop, curve keyboard, step toggle, scope control, 12 viewport/layout checks; no page errors.');
 }finally{await browser.close();}
})().catch(err=>{console.error(err);process.exit(1)});

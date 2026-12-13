from pathlib import Path
from playwright.sync_api import sync_playwright
import os
html=(Path(__file__).resolve().parents[1]/'index.html').read_text()
mock="""(()=>{let data={};Object.defineProperty(window,'localStorage',{configurable:true,value:{getItem:k=>data[k]??null,setItem:(k,v)=>data[k]=String(v),removeItem:k=>delete data[k]}})})()"""
html=html.replace('<script>','<script>'+mock+'</script><script>',1)
with sync_playwright() as pw:
    opts={'headless':True,'args':['--no-sandbox','--disable-dev-shm-usage']}
    if os.getenv('CHROMIUM_EXECUTABLE'):opts['executable_path']=os.environ['CHROMIUM_EXECUTABLE']
    b=pw.chromium.launch(**opts);p=b.new_page(viewport={'width':1280,'height':900});p.set_default_timeout(4000);errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.on('dialog',lambda d:d.accept('Review delivery' if d.type=='prompt' else None));p.set_content(html,wait_until='domcontentloaded');n=0
    def check(ok,label):
        global n
        assert ok,label
        n+=1;print('PASS:',label,flush=True)
    p.select_option('#themeChoice','dark');check(p.evaluate('document.documentElement.dataset.theme')=='dark','dark mode');p.select_option('#themeChoice','light');check(p.evaluate('document.documentElement.dataset.theme')=='light','light mode');p.emulate_media(color_scheme='dark');p.select_option('#themeChoice','system');check(p.evaluate('document.documentElement.dataset.theme')=='dark','system mode')
    p.fill('#source','Build a fast website for our store within 2 weeks.');p.click('#analyse');p.locator('[data-cue-question]').first.click();check(p.locator('#page3').is_visible(),'cue navigation');p.click('#toGate');p.click('#toBrief');p.click('#addRoadTask');check(p.locator('[data-task-edit]').count()==1,'custom task');p.locator('[data-task-edit]').click();check(p.locator('[data-task-edit]').count()==1,'edit task');p.locator('[data-task-delete]').click();check(p.locator('[data-task-edit]').count()==0,'delete task');p.click('#addRoadTask');check(p.evaluate('Object.values(snapshot().roadmapMeta).some(m=>m.title==="Review delivery")'),'custom task in backup');p.evaluate('restore(snapshot())');check(p.locator('[data-task-edit]').count()==1,'custom task restored');
    for theme in ['light','dark']:
        p.select_option('#themeChoice',theme)
        for step in range(1,6):
            p.evaluate(f'go({step})')
            for width in [320,375,768,1280]:
                p.set_viewport_size({'width':width,'height':900});check(p.evaluate('document.documentElement.scrollWidth<=innerWidth'),f'{theme} step {step} at {width}px')
    check(not errors,'no page errors');b.close();print(f'PASS: {n} assertions',flush=True)

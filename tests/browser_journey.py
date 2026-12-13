"""Release 6.1 browser regression, served over HTTP with real localStorage.
Install playwright and Chromium first. Set CHROMIUM_EXECUTABLE if needed.
"""
from pathlib import Path
import os, json, threading, functools, tempfile
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
class Handler(SimpleHTTPRequestHandler):
    def log_message(self,*args): pass
server=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Handler,directory=str(ROOT)))
threading.Thread(target=server.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{server.server_port}/index.html'
count=0
def check(condition,label):
    global count
    assert condition,label
    count+=1
    print('PASS:',label,flush=True)
try:
    with sync_playwright() as pw, tempfile.TemporaryDirectory() as profile:
        opts=dict(headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
        if os.getenv('CHROMIUM_EXECUTABLE'):opts['executable_path']=os.environ['CHROMIUM_EXECUTABLE']
        browser=pw.chromium.launch_persistent_context(profile,**opts,accept_downloads=True,viewport={'width':1280,'height':900})
        page=browser.pages[0];page.set_default_timeout(4000);errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
        answer={'text':None}
        def dialog(d):
            if d.type=='prompt':
                d.accept(answer['text']) if answer['text'] is not None else d.dismiss()
            else:d.accept()
        page.on('dialog',dialog)
        shim=os.getenv('PRISMLY_SHIM')=='1'
        html=(ROOT/'index.html').read_text()
        if shim:
            mock="""(()=>{let data=JSON.parse(window.name||'{}');Object.defineProperty(window,'localStorage',{configurable:true,value:{getItem:k=>data[k]??null,setItem:(k,v)=>{data[k]=String(v);window.name=JSON.stringify(data)},removeItem:k=>{delete data[k];window.name=JSON.stringify(data)}}})})()"""
            html=html.replace('<script>','<script>'+mock+'</script><script>',1)
            page.set_content(html,wait_until='domcontentloaded')
        else:page.goto(url,wait_until='domcontentloaded',timeout=6000)
        check(page.title().startswith('Prismly'),'application loads (shim)' if shim else 'HTTP-origin application loads')
        check('Developed by Team 1272250903' in page.locator('footer').inner_text(),'team branding')
        page.select_option('#themeChoice','dark');check(page.evaluate('document.documentElement.dataset.theme')=='dark','dark theme')
        page.select_option('#themeChoice','light');check(page.evaluate('document.documentElement.dataset.theme')=='light','light theme')
        page.emulate_media(color_scheme='dark');page.select_option('#themeChoice','system');check(page.evaluate('document.documentElement.dataset.theme')=='dark','system follows dark')
        page.emulate_media(color_scheme='light');page.wait_for_function('document.documentElement.dataset.theme==="light"');check(True,'system follows live change')
        page.select_option('#themeChoice','dark');check(page.evaluate('localStorage.getItem("prismly_appearance")')=='dark','appearance saved')
        def analyse(text,kind='Website / software',context=''):
            page.evaluate('resetProject()');page.evaluate('(k)=>selectKind(k)',kind);page.fill('#source',text);page.fill('#context',context);page.click('#analyse')
        analyse('!!!!!!!!!!!!');check(page.evaluate('questions.length')==0,'reject punctuation-only source')
        for k in page.evaluate('Object.keys(modeQs)'):
            analyse('Organize a project with a clear outcome and practical next steps.',k)
            check(page.evaluate('questions.filter(q=>q.id.startsWith("mode_")).length')==3,k+' tailored prompts')
        analyse('Build a website for our store. No login required.','Website / software','Every user must register. It must be fast and premium.')
        check(page.evaluate('reqs.filter(r=>r.status==="inferred").length')>=2,'context ambiguity')
        check(page.evaluate('gateData().conflicts.some(r=>r.evidence.includes("Every user must register."))'),'context conflict evidence')
        page.locator('[data-cue-question]').first.click();check(page.locator('#page3').is_visible(),'radar opens linked question');page.click('#backEvidence')
        edit=page.locator('[data-edit]').first;rid=edit.get_attribute('data-edit');edit.fill('Fabricated budget is ₹50000.');edit.dispatch_event('change')
        page.locator(f'[data-classify="{rid}"]').select_option('explicit');check(page.evaluate('(id)=>reqs.find(r=>r.id===id).status!=="explicit"',rid),'provenance enforcement')
        conflict=page.locator('[data-review-conflict]').first;cid=conflict.get_attribute('data-review-conflict');page.locator(f'[data-remove="{cid}"]').click();check(page.evaluate('(id)=>reqs.some(r=>r.id===id)',cid),'conflict cannot be deleted')
        conflict.click();check(page.evaluate('gateData().conflicts.length')==1,'cancelled resolution stays open')
        answer['text']='The owner confirmed registration applies only to account holders.';conflict.click();check(page.evaluate('gateData().conflicts.length')==0,'reasoned conflict closure');conflict.click();check(page.evaluate('gateData().conflicts.length')==1,'conflict reopening');conflict.click()
        page.click('#toQuestions');answer['text']='Who owns product photography?';page.click('#addQuestion');check(page.get_by_text(answer['text'],exact=True).count()==1,'custom question creation');answer['text']='Who owns product and brand photography?';page.locator('[data-edit-question]').first.click();check(page.get_by_text(answer['text'],exact=True).count()==1,'custom question editing')
        page.evaluate('questions.forEach(q=>{q.status="resolved";q.answer="?"})');page.click('#toGate');page.select_option('#gateChoice','commit');check('DECISIONS OPEN' in page.locator('#gateReport').inner_text(),'placeholder answers blocked')
        page.evaluate('questions.forEach(q=>{q.status="resolved";q.answer="Confirmed by the project owner for this synthetic test"});renderGate()');check('CHECKS PASSED' in page.locator('#gateReport').inner_text(),'synthetic checklist closure')
        page.evaluate('questions.find(q=>q.id==="approver").status="open";renderGate()');page.select_option('#gateChoice','estimate');check('DECISIONS OPEN' in page.locator('#gateReport').inner_text(),'critical question blocks estimate');page.evaluate('questions.find(q=>q.id==="approver").status="resolved";renderGate()');page.click('#toBrief')
        check('Execute, review and hand over' in page.locator('#roadmapList').inner_text(),'execution task retained');check(page.locator('[data-road="task_resolve_critical_decisions"]').is_checked(),'automatic decision completion')
        page.locator('[data-road="task_approval_handover"]').check();page.locator('[data-road="task_execute_review"]').check();page.evaluate('questions.find(q=>q.id==="budget").status="open";buildRoadmap();persist()');check(not page.locator('[data-road="task_resolve_critical_decisions"]').is_checked(),'reopened decision invalidates task');check(page.locator('[data-road="task_execute_review"]').is_disabled(),'execution blocked')
        page.locator('[data-owner="task_execute_review"]').fill('Test owner');page.locator('[data-date="task_execute_review"]').fill('2027-01-15')
        with page.expect_download(timeout=5000) as dl:page.click('#exportRoadmap')
        text=Path(dl.value.path()).read_text();check('Test owner' in text and '2027-01-15' in text,'roadmap metadata exported')
        answer['text']='Check delivery quality';page.click('#addRoadTask');check(page.get_by_text('Check delivery quality',exact=False).count()>0,'custom roadmap task added');page.locator('[data-task-edit]').click();check(page.locator('[data-task-edit]').count()==1,'custom roadmap task editable');page.fill('#briefText','MANUAL BRIEF TEST');page.click('#saveLocal')
        if shim:
            saved=page.evaluate('window.name');page.close();page=browser.new_page();page.set_default_timeout(4000);page.on('pageerror',lambda e:errors.append(str(e)));page.on('dialog',dialog);page.evaluate('(value)=>window.name=value',saved);page.set_content(html,wait_until='domcontentloaded')
        else:page.reload(wait_until='domcontentloaded')
        check(page.locator('#themeChoice').input_value()=='dark','appearance restored');check(page.locator('[data-task-edit]').count()==1,'custom roadmap task restored')
        check(page.locator('#briefText').input_value()=='MANUAL BRIEF TEST','shim reload restores brief' if shim else 'real-origin reload restores brief')
        with page.expect_download(timeout=5000) as dl:page.click('#exportData')
        backup=Path(dl.value.path()).read_bytes();check(json.loads(backup)['brief']=='MANUAL BRIEF TEST','JSON export includes edited brief');page.evaluate('resetProject()');page.locator('#importFile').set_input_files({'name':'backup.json','mimeType':'application/json','buffer':backup});page.wait_for_function('$("briefText").value==="MANUAL BRIEF TEST"');check(True,'JSON round trip')
        for stage in [1,2,3,4,5]:
            page.evaluate(f'go({stage})')
            for width in [320,375,768,1280]:
                page.set_viewport_size({'width':width,'height':900});check(page.evaluate('document.documentElement.scrollWidth<=innerWidth'),f'stage {stage} at {width}px no overflow')
        check(not errors,'no uncaught browser errors');browser.close()
        if not shim:
            browser=pw.chromium.launch_persistent_context(profile,**opts);page=browser.pages[0];page.goto(url,wait_until='domcontentloaded',timeout=6000);check(page.locator('#briefText').input_value()=='MANUAL BRIEF TEST','browser restart restores real localStorage');browser.close()
finally:server.shutdown()
print(f'PASS: {count} browser assertions',flush=True)

from pathlib import Path
from playwright.sync_api import sync_playwright
import os
ROOT=Path(__file__).resolve().parents[1]
HTML=(ROOT/'index.html').read_text(encoding='utf-8')
STORAGE_MOCK="""(()=>{let data={};try{data=JSON.parse(window.name||'{}')}catch(e){};const api={getItem:k=>Object.prototype.hasOwnProperty.call(data,k)?data[k]:null,setItem:(k,v)=>{data[k]=String(v);window.name=JSON.stringify(data)},removeItem:k=>{delete data[k];window.name=JSON.stringify(data)}};Object.defineProperty(window,'localStorage',{configurable:true,value:api})})()"""
with sync_playwright() as pw:
    browser=pw.chromium.launch(headless=True,executable_path=os.environ.get('CHROMIUM_EXECUTABLE') or None,args=['--no-sandbox','--disable-dev-shm-usage'])
    page=browser.new_page(viewport={'width':1280,'height':900})
    page.set_default_timeout(7000)
    HTML=HTML.replace('<script>', '<script>'+STORAGE_MOCK+'</script><script>', 1)
    errors=[]
    dialog_action={'accept':False}
    page.on('pageerror',lambda error: errors.append(str(error)))
    page.on('dialog',lambda d:d.accept() if dialog_action['accept'] else d.dismiss())
    page.set_content(HTML)
    assert page.title().startswith('Prismly')
    # Release 6 merge: Claude's domain-specific exclusions, retained alongside
    # Release 5's fuller three-question-per-type intake.
    type_rules = [
        ('Website / software', []),
        ('Design / creative', ['maintenance']),
        ('Business service', ['maintenance']),
        ('Event', ['platform','maintenance']),
        ('Research / academic', ['maintenance']),
        ('Marketing / campaign', ['maintenance']),
        ('Operations / process', ['maintenance']),
        ('Personal / life admin', ['platform','maintenance']),
        ('Other', []),
    ]
    for kind, excluded in type_rules:
        page.evaluate('resetProject()')
        page.evaluate(f"selectKind({kind!r})")
        page.fill('#source', 'Help me organise a practical project with a clear outcome and next steps.')
        page.click('#analyse')
        ids=page.evaluate('[...questions].map(q=>q.id)')
        for rule_id in excluded:
            assert rule_id not in ids, f'{kind} should not ask the {rule_id} rule question'
        assert len([q for q in ids if q.startswith('mode_')]) == 3, f'{kind} should retain three tailored prompts'
        if kind in ['Website / software','Other']:
            assert 'platform' in ids and 'maintenance' in ids, f'{kind} should retain applicable general rules'
    page.evaluate('resetProject()')
    page.evaluate('resetProject()')
    page.evaluate("selectKind('Website / software')")
    page.click('#analyse')
    assert 'Paste the original request first' in page.locator('#toast').inner_text()
    page.fill('#source','hi'); page.click('#analyse')
    assert 'at least 12 characters' in page.locator('#toast').inner_text()
    page.fill('#source','We have no budget, no deadline, no approver and no success criteria. I want a website. No login required for visitors. Login is required for all users.')
    page.click('#analyse')
    page.click('#toQuestions'); page.click('#toGate'); page.select_option('#gateChoice','estimate')
    gate=page.locator('#gateReport').inner_text()
    assert 'DECISIONS OPEN' in gate and 'Budget / commercial context' in gate
    page.click('#backQuestions')
    page.locator('[data-qstatus="budget"]').select_option('resolved')
    page.click('#toGate')
    assert 'Budget / commercial context' in page.locator('#gateReport').inner_text()
    # Even fully answered critical items cannot pass while a conflict remains unreviewed.
    page.click('#backQuestions')
    for qid in ['budget','timeline','scope','acceptance']:
        page.locator(f'[data-qanswer="{qid}"]').fill('Confirmed for test')
        page.locator(f'[data-qstatus="{qid}"]').select_option('resolved')
    page.click('#toGate')
    assert 'DECISIONS OPEN' in page.locator('#gateReport').inner_text()
    # Explicitly reviewing the conflict removes that gate blocker.
    page.evaluate('go(2)')
    page.locator('[data-review-conflict]').first.click()
    page.click('#toQuestions'); page.click('#toGate')
    assert 'CHECKS PASSED' in page.locator('#gateReport').inner_text()
    # Build and edit brief; edits are saved and restored.
    page.click('#toBrief')
    original=page.locator('#briefText').input_value()
    page.fill('#briefText',original+'\nMANUAL EDIT TEST')
    page.click('#saveLocal')
    assert 'MANUAL EDIT TEST' in page.locator('#briefText').input_value()
    # Verify stored state contains the edited brief and current decisions.
    stored=page.evaluate("JSON.parse(localStorage.getItem('prismly_project_v5'))")
    assert 'MANUAL EDIT TEST' in stored['brief'] and stored['briefEdited'] is True
    # Restore from the same saved object after clearing in-memory state.
    page.evaluate("reqs=[]; questions=[]; originalText=''; projectContext=''; $('briefText').value=''; restore()")
    assert 'MANUAL EDIT TEST' in page.locator('#briefText').input_value()
    assert page.locator('#page5').is_visible()
    # Same-source reanalysis must retain edits and not duplicate findings.
    count=page.locator('#requirements .req').count()
    page.evaluate('go(1)'); page.click('#analyse')
    assert page.locator('#requirements .req').count()==count
    # A changed request cancelled by the user must not replace the prior analysis.
    old_source=page.locator('#source').input_value()
    page.evaluate('go(1)')
    page.fill('#source','A completely different request with new requirements and a new deadline.')
    page.click('#analyse')
    assert page.locator('#requirements .req').count()==count
    page.fill('#source',old_source); page.click('#analyse')
    # User-edited findings are not represented as source-backed explicit facts.
    page.locator('#requirements textarea').first.fill('User changed statement')
    page.locator('#requirements textarea').first.dispatch_event('change')
    page.click('#toQuestions'); page.click('#toGate')
    page.click('#toBrief')
    assert 'MANUAL EDIT TEST' in page.locator('#briefText').input_value()
    dialog_action['accept']=True
    page.evaluate('go(4)')
    page.click('#toBrief')
    assert 'USER-ADDED OR USER-EDITED ITEMS' in page.locator('#briefText').input_value()
    assert 'User changed statement' in page.locator('#briefText').input_value()
    # Currency and non-Latin strings survive comparison normalisation.
    page.click('#changeTab')
    page.fill('#newMessage','सब कुछ रद्द कर दीजिए। $50,000')
    page.click('#compare')
    assert 'New or changed wording' in page.locator('#changeResults').inner_text()
    # Clear removes the stored project and visible draft.
    page.click('#restart')
    assert page.locator('#source').input_value()==''
    assert page.evaluate("localStorage.getItem('prismly_project_v5')") is None
    # Legacy Release 4 data migrates without losing the edited brief or answered decisions.
    page.evaluate("localStorage.setItem('prismly_project_v4', JSON.stringify({kind:'Event',title:'Legacy event',source:'Plan a community event with a venue and guest list.',context:'',reqs:[{id:'old1',status:'inferred',text:'Custom requirement',source:'Added by user'}],questions:[{title:'Budget / commercial limit',question:'What is the budget?',status:'resolved',answer:'₹10,000',priority:5,critical:true}],brief:'Legacy saved brief',roadmapDone:{0:true}})); restore()")
    assert page.locator('#projectTitle').input_value()=='Legacy event'
    assert page.locator('#briefText').input_value()=='Legacy saved brief'
    assert page.locator('#requirements .tag.user').count()==1
    assert page.evaluate("JSON.parse(localStorage.getItem('prismly_project_v5')).version")==5
    assert page.evaluate("JSON.parse(localStorage.getItem('prismly_project_v5')).briefEdited") is True
    # Focused rule probes: negation, abbreviations, currency and Unicode comparison.
    assert page.evaluate("extractConflicts('No login required for visitors.', ['No login required for visitors.']).length") == 0
    assert page.evaluate("splitSentences('Our limit is Rs. 50,000. Launch next week.').length") == 2
    assert page.evaluate("extractConflicts('Budget ₹10,000. Budget ₹5 lakh.', ['Budget ₹10,000.','Budget ₹5 lakh.']).length") == 1
    assert page.evaluate("normalizedKey('₹50,000') !== normalizedKey('$50,000') && normalizedKey('-10 degrees') !== normalizedKey('10 degrees') && normalizedKey('C++') !== normalizedKey('C#')") is True
    for width in [320,375,768,1280]:
        page.set_viewport_size({'width':width,'height':900})
        assert page.evaluate('document.documentElement.scrollWidth <= window.innerWidth'), f'horizontal overflow at {width}px'
    # Storage quota failure must not disable in-memory roadmap interaction.
    page.evaluate("localStorage.setItem=function(){throw new Error('quota')}; localStorage.getItem=function(){return null}; localStorage.removeItem=function(){}")
    page.evaluate('go(1)')
    page.click('#sample'); page.click('#analyse'); page.click('#toQuestions'); page.click('#toGate'); page.click('#toBrief')
    road=page.locator('[data-road]').first
    road.check()
    assert road.is_checked()
    assert not errors, errors
    browser.close()
print('PASS: Release 6 browser journey, merge regressions and Release 5 trust probes (Chromium via in-memory page/storage shim)')

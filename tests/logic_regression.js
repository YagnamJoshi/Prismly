// Runs original embedded business logic in an isolated DOM/storage stub.
const fs=require('fs'),vm=require('vm'),assert=require('node:assert/strict'),path=require('path');
const html=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8');
const nodes=new Map(),data=new Map();
function node(id){if(!nodes.has(id))nodes.set(id,{value:'',innerHTML:'',textContent:'',classList:{toggle(){},add(){},remove(){}},addEventListener(){},querySelectorAll(){return[]},querySelector(){return null},focus(){},selectedOptions:[{textContent:'Commit'}]});return nodes.get(id)}
const ctx=vm.createContext({console,document:{getElementById:node,querySelectorAll:()=>[],querySelector:()=>null},window:{addEventListener(){},scrollTo(){},setTimeout(){},clearTimeout(){}},localStorage:{getItem(k){return data.get(k)??null},setItem(k,v){data.set(k,v)},removeItem(k){data.delete(k)}},confirm:()=>true,prompt:()=> 'Who owns the deliverables?'});
vm.runInContext(html.split('<script>')[1].split('</script>')[0],ctx);
let count=0;function check(label,expr){assert.equal(vm.runInContext(expr,ctx),true,label);console.log('PASS:',label);count++}
check('budget range',`extractConflicts('Budget is ₹20,000 to ₹30,000.',[]).length===0`);
check('equivalent duration',`extractConflicts('Delivery in 7 days or 1 week.',[]).length===0`);
check('currency distinction',`extractConflicts('Budget is $500. Budget is ₹500.',[]).length===1`);
check('role-specific access example',`extractConflicts('Guest checkout is available. Admins need a user account.',[]).length===0`);
check('both evidence statements',`extractConflicts('No login required. Every user must register.',[])[0].evidence.length===2`);
check('case-sensitive identifiers',`normalizedKey('userID')!==normalizedKey('userid')`);
check('punctuation-only source rejected',`resetProject();$('source').value='!!!!!!!!!!!!';analyse();questions.length===0`);
check('unrelated negation does not suppress timing or scope',`resetProject();$('source').value='We do not want modern styling but need everything delivered ASAP.';analyse();reqs.filter(r=>r.status==='inferred').length===2`);
check('context ambiguity',`resetProject();$('source').value='Build a website for the store.';$('context').value='It must be fast and premium.';analyse();reqs.filter(r=>r.sourceType==='context wording cue').length===2`);
check('mentioned but unknown topics still asked',`resetProject();$('source').value='The customer has not decided on security, payment, or the platform.';analyse();['security','dependencies','platform'].every(id=>questions.some(q=>q.id===id))`);
check('placeholder blocked',`questions.forEach(q=>{q.status='resolved';q.answer='?'});$('gateChoice').value='commit';renderGate();$('gateReport').innerHTML.includes('DECISIONS OPEN')`);
check('missing scope cannot pass',`questions.forEach(q=>{q.status='resolved';q.answer='Confirmed by owner'});questions=questions.filter(q=>q.id!=='scope');$('gateChoice').value='estimate';renderGate();$('gateReport').innerHTML.includes('DECISIONS OPEN')`);
check('critical unresolved approver blocks estimate',`resetProject();$('source').value='Help me with a project and deliverables.';analyse();questions.forEach(q=>{q.status='resolved';q.answer='Confirmed by owner'});questions.find(q=>q.id==='approver').status='open';$('gateChoice').value='estimate';renderGate();$('gateReport').innerHTML.includes('DECISIONS OPEN')`);
check('execution task always retained',`buildRoadmap();$('roadmapList').innerHTML.includes('Execute, review and hand over')`);
check('reopening decision resets task',`roadmapDone.task_resolve_critical_decisions=true;questions.find(q=>q.id==='budget').status='open';buildRoadmap();roadmapDone.task_resolve_critical_decisions===false`);
check('custom question accepts text',`$('addQuestion').onclick();questions.at(-1).question==='Who owns the deliverables?'`);
check('edited source is not original evidence',`(()=>{const r=reqs.find(r=>r.sourceType==='original');r.edited=true;r.text='Changed statement';return !sourceBacked(r)})()`);
check('export schema contains restoration state',`(()=>{const s=snapshot();return Array.isArray(s.reqs)&&typeof s.analysedKey==='string'&&typeof s.briefEdited==='boolean'})()`);
check('personal estimate has tailored mandatory decisions',`resetProject();selectKind('Personal / life admin');$('source').value='Plan a personal study schedule and daily tasks.';analyse();questions.forEach(q=>{q.status='resolved';q.answer='Confirmed by the owner'});questions.find(q=>q.id==='budget').status='open';questions.find(q=>q.id==='approver').status='open';questions.find(q=>q.id.endsWith('_2')&&q.id.startsWith('mode_')).status='open';gateData('estimate').criticalOpen.length===0&&gateData('commit').criticalOpen.length===3`);
check('storage changed externally cannot be overwritten',`localStorage.setItem(STORAGE_KEY,'different revision');persist()===false`);
console.log('PASS:',count,'logic assertions');

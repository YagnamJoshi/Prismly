from pathlib import Path
import re, subprocess, tempfile
from html.parser import HTMLParser
ROOT=Path(__file__).resolve().parents[1]
html=(ROOT/'index.html').read_text(encoding='utf-8')
class Parser(HTMLParser): pass
Parser().feed(html)
script=re.search(r'<script>(.*?)</script>',html,re.S).group(1)
with tempfile.NamedTemporaryFile('w',suffix='.js',delete=False,encoding='utf-8') as f:
    f.write(script); name=f.name
subprocess.run(['node','--check',name],check=True)
required=['prismly_project_v5','function resetProject','function settled','function extractConflicts','function splitSentences','briefEdited','roadmapDone','conflictReviewed','sourceType','aria-pressed','data-qstatus','data-review-conflict','skipRuleIds','activeRules=rules.filter','Personal / life admin','Research / academic']
missing=[x for x in required if x not in html]
assert not missing, f'Missing required hooks: {missing}'
assert 'originalText.length<12' not in script
assert 'replace(/[^a-z0-9 ]/g' not in script
assert "CHECKS PASSED" in script
assert 'draftSource' in script and 'roadmapMeta' in script
print('PASS: HTML parser, JavaScript syntax, Release 6 safeguards, domain filtering and feature hooks')
# The separate logic regression and browser suite establish behavior; this file only checks structure/syntax.
Path(name).unlink(missing_ok=True)

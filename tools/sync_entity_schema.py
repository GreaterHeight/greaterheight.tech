#!/usr/bin/env python3
"""Make the Organization entity identical in every JSON-LD block on the site.

- one @id: https://greaterheight.tech/#organization (references to the old #org are rewritten)
- logo = the real logo file; sameAs = the five company profiles linked in the site footer
- address = 17B Debo Aina Street, Omole Phase 1, Ikeja, Lagos, NG
- drops claims that are wrong or unverifiable in markup: numberOfEmployees, iso6523Code, contactOption TollFree
Idempotent. Run: python3 tools/sync_entity_schema.py [--check]
"""
import glob, json, os, re, sys
CHECK = '--check' in sys.argv
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ORG = 'https://greaterheight.tech/#organization'
LOGO = 'https://greaterheight.tech/assets/images/logo/greaterheight-logo.png'
SAMEAS = ["https://www.linkedin.com/company/greaterheight-tech", "https://twitter.com/greaterheightng",
          "https://www.facebook.com/greaterheighttech", "https://www.instagram.com/greaterheighttech",
          "https://www.youtube.com/@greaterheighttech"]
STREET = '17B Debo Aina Street, Omole Phase 1'
assert os.path.isfile('assets/images/logo/greaterheight-logo.png')
LD = re.compile(r'(<script[^>]*application/ld\+json[^>]*>)(.*?)(</script>)', re.S)

def is_org(it):
    t = it.get('@type'); t = t if isinstance(t, list) else [t]
    return 'Organization' in t or 'LocalBusiness' in t

def fix_address(a):
    if not isinstance(a, dict) or a.get('@type') != 'PostalAddress': return a
    if 'streetAddress' in a or a.get('addressLocality') in ('Ikeja', 'Ikeja, Lagos'):
        a = dict(a); a.update({'streetAddress': STREET, 'addressLocality': 'Ikeja', 'addressRegion': 'Lagos', 'addressCountry': 'NG'})
        a = {k: a[k] for k in ('@type', 'streetAddress', 'addressLocality', 'addressRegion', 'addressCountry')}
    return a

def walk(x):
    if isinstance(x, list): return [walk(i) for i in x]
    if not isinstance(x, dict): return x
    x = {k: walk(v) for k, v in x.items()}
    if x.get('@id') == 'https://greaterheight.tech/#org': x['@id'] = ORG
    if is_org(x):
        if 'logo' in x: x['logo'] = LOGO
        if 'sameAs' in x: x['sameAs'] = SAMEAS
        if 'address' in x: x['address'] = fix_address(x['address'])
        for k in ('numberOfEmployees', 'iso6523Code'): x.pop(k, None)
    if x.get('@type') == 'ContactPoint': x.pop('contactOption', None)
    if x.get('@type') == 'PostalAddress': x = fix_address(x)
    return x

changed = []
for f in sorted(glob.glob('**/*.html', recursive=True)):
    if f.startswith(('node_modules', '_', 'fr/')): continue
    s = open(f, encoding='utf-8', errors='ignore').read(); touched = False
    def sub(m):
        global touched
        try: j = json.loads(m.group(2))
        except Exception: return m.group(0)
        k = walk(j)
        if k == j: return m.group(0)
        touched = True
        return m.group(1) + '\n' + json.dumps(k, ensure_ascii=False, indent=2) + '\n' + m.group(3)
    n = LD.sub(sub, s)
    if touched:
        changed.append(f)
        if not CHECK: open(f, 'w', encoding='utf-8').write(n)
print(('would change' if CHECK else 'changed'), len(changed), 'files')
sys.exit(1 if (CHECK and changed) else 0)

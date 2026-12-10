#!/usr/bin/env python3
"""Publish reviewed FAQ sections on the pages whose hidden FAQ markup was removed.

Reads _notes/faq-markup-removed.json (Q&A saved when invisible FAQPage markup was taken out), applies the
review decisions below, and inserts a visible accordion section before the closing call-to-action band.
Idempotent: skips pages that already have id="faq". After running, run tools/sync_faq_schema.py to mark the
visible FAQ up as FAQPage JSON-LD.
House rules applied: no invented figures, no unpublished commitments, no named people, no em dashes.
"""
import json, os, re, html
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
data = json.load(open('_notes/faq-markup-removed.json', encoding='utf-8'))

# Review decisions, keyed by the question's number in the saved file (1 to 115, in file order).
ELIMINATE = {
 3:  'Remote/hybrid policy is unpublished; reinstate once the firm confirms its position',
 38: 'Unsourced speed claim ("twice the speed")',
 39: 'Unpublished commitment about client-data handling',
 75: 'Invented phase timelines',
 88: 'Invented audit duration',
 95: 'Commercial commitment (no billing for rework) that was never published',
 97: 'Invented prototyping durations',
 113: 'Invented mandatory transition period',
 114: 'Invented support tiers',
}
REWRITE = {  # whole-answer rewrites that remove invented figures or commitments
 87: "Emergency incidents are handled under the response targets set out in the client's SLA. Targets depend on the support arrangement and the severity of the issue, and they are agreed in writing before the engagement starts. For a critical production outage, where a system is completely unavailable or losing data, the priority is to triage the problem and restore service through a fix or a rollback. After the incident we provide a written report covering the root cause, the steps taken to resolve it, and the measures put in place to prevent a recurrence.",
 90: "Maintenance retainers are priced monthly, based on the complexity of the application, the response-time targets required, and the volume of maintenance work expected each month. The fee is agreed in advance, so you know what maintenance will cost before the work happens, rather than receiving variable invoices for ad hoc work. We scope the retainer after a short review of the application.",
 112: "Response times are defined in the SLA agreed for each client, and they depend on the support arrangement and how severe the issue is. Critical issues, such as a production system being down or a risk of data loss, are treated first. We agree the response targets in writing before the engagement begins, and we keep you updated on progress until the issue is resolved.",
 115: "Retainer pricing is based on the size and complexity of the product being supported (the number of services, infrastructure components and integrations), the response-time targets in the SLA, and the volume of maintenance hours allocated each month. We quote after a short product assessment, usually a call and a review of the codebase, so the quote reflects what your product actually needs rather than a generic bracket. Contract length and notice terms are agreed in the engagement agreement.",
}
EDIT = {  # small removals of unsourced figures, superlatives or names
 13: [(", which research consistently identifies as one of the key barriers to youth employment in Nigeria's technology sector.", ".")],
 41: [(" The engagement typically spans four to eight weeks depending on scope.", "")],
 50: [("OpenAI GPT-4o and earlier GPT series", "OpenAI's GPT models")],
 60: [("that reduce on-demand pricing by 40 to 70 per cent in exchange for", "that reduce on-demand pricing in exchange for")],
 68: [(", which typically identifies 20 to 40 per cent in savings without any change to architecture", ", which often identifies savings without any change to architecture"),
      ("which reduce on-demand pricing by 40 to 70 per cent.", "which reduce on-demand pricing in return for a usage commitment.")],
 76: [("is the most common reason organisations", "is a common reason organisations")],
 83: [(", developed by Ralph Kimball, that", " that")],
 107: [("and scales well through hundreds of tenants", "and scales well for many products")],
}

def _dash(sentence):
    n = sentence.count(' — ')
    if n == 0: return sentence
    if n >= 2:  # paired dashes around an aside: use commas
        return sentence.replace(' — ', ', ')
    before, after = sentence.split(' — ')
    # an aside or example continues the clause (comma); an explanation is a new clause (colon)
    if re.match(r'(for example|such as|including|typically|usually|which|and |or |but )', after, re.I):
        return before + ', ' + after
    return before + ': ' + after

def clean_text(s):
    s = re.sub(r'\s+', ' ', s).strip()
    return ' '.join(_dash(x) for x in re.split(r'(?<=[.!?])\s+', s))

CSS = """
    .ghfaq-wrap{max-width:820px;margin:0 auto;}
    .ghfaq-list{margin-top:var(--sp-5);border-top:1px solid var(--border);}
    .ghfaq-item{border-bottom:1px solid var(--border);}
    .ghfaq-q{display:flex;align-items:flex-start;justify-content:space-between;gap:var(--sp-4);width:100%;padding:var(--sp-5) 0;background:none;border:none;cursor:pointer;text-align:left;font-family:var(--font);font-size:var(--ts-md);font-weight:700;color:var(--txt);line-height:1.4;}
    .ghfaq-q:hover{color:var(--cr);}
    .ghfaq-icon{flex-shrink:0;width:22px;height:22px;position:relative;margin-top:2px;}
    .ghfaq-icon::before,.ghfaq-icon::after{content:'';position:absolute;left:50%;top:50%;width:14px;height:2px;margin:-1px 0 0 -7px;background:var(--cr);transition:transform var(--dur-fast);}
    .ghfaq-icon::after{transform:rotate(90deg);}
    .ghfaq-q[aria-expanded="true"] .ghfaq-icon::after{transform:rotate(0deg);}
    .ghfaq-a{padding:0 var(--sp-7) var(--sp-5) 0;}
    .ghfaq-a[hidden]{display:none;}
    .ghfaq-a p{font-size:var(--ts-base);color:var(--txt-2);line-height:1.75;margin-bottom:var(--sp-3);max-width:70ch;}
    @media(max-width:640px){.ghfaq-a{padding-right:0;}.ghfaq-q{font-size:var(--ts-base);}}
"""

def paras(a):
    sents = re.split(r'(?<=[.!?])\s+(?=[A-Z])', a)
    out, cur = [], []
    for s in sents:
        cur.append(s)
        if len(' '.join(cur).split()) >= 60:
            out.append(' '.join(cur)); cur = []
    if cur:
        if out and len(' '.join(cur).split()) < 20: out[-1] += ' ' + ' '.join(cur)
        else: out.append(' '.join(cur))
    return out

def section(items):
    rows = ''
    for i, (q, a) in enumerate(items, 1):
        body = ''.join(f'<p>{html.escape(p, quote=False)}</p>' for p in paras(a))
        rows += (f'          <div class="ghfaq-item">\n'
                 f'            <button class="ghfaq-q" type="button" id="faq-q-{i}" aria-expanded="false" aria-controls="faq-a-{i}"><span>{html.escape(q, quote=False)}</span><span class="ghfaq-icon" aria-hidden="true"></span></button>\n'
                 f'            <div class="ghfaq-a" id="faq-a-{i}" role="region" aria-labelledby="faq-q-{i}">{body}</div>\n'
                 f'          </div>\n')
    return ('  <section class="section section-alt" id="faq" aria-labelledby="faq-heading">\n    <div class="container">\n      <div class="ghfaq-wrap">\n'
            '        <h2 class="section-title" id="faq-heading">Frequently asked questions</h2>\n        <div class="ghfaq-list">\n' + rows +
            '        </div>\n      </div>\n    </div>\n'
            "    <script>document.querySelectorAll('.ghfaq-q').forEach(function(b){var a=document.getElementById(b.getAttribute('aria-controls'));a.hidden=true;b.addEventListener('click',function(){var o=b.getAttribute('aria-expanded')==='true';b.setAttribute('aria-expanded',String(!o));a.hidden=o;});});</script>\n"
            '  </section>\n\n')

n = 0; log = []; published = 0
for page, items in data.items():
    keep = []
    for it in items:
        n += 1
        q, a = it['q'], it['a']
        if n in ELIMINATE:
            log.append({'n': n, 'page': page, 'q': q, 'decision': 'eliminated', 'reason': ELIMINATE[n]}); continue
        if n in REWRITE:
            a = REWRITE[n]; d = 'rewritten (invented figures or commitments removed)'
        elif n in EDIT:
            for old, new in EDIT[n]:
                assert old in a, (n, old)
                a = a.replace(old, new)
            d = 'edited (unsourced figure, superlative or name removed)'
        else:
            d = 'kept'
        keep.append((clean_text(q), clean_text(a)))
        log.append({'n': n, 'page': page, 'q': q, 'decision': d})
    s = open(page, encoding='utf-8').read()
    if 'id="faq"' in s:
        print('skip (already has FAQ):', page); continue
    anchor = '  <section class="cta-band'
    assert s.count(anchor) == 1, page
    assert s.count('</style>') >= 1
    s = s.replace('</style>', CSS + '  </style>', 1) if '.ghfaq-wrap' not in s else s
    s = s.replace(anchor, section(keep) + anchor)
    open(page, 'w', encoding='utf-8').write(s)
    published += len(keep)
    print(f'{page}: {len(keep)} published')
json.dump(log, open('_notes/faq-review.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('total published', published, 'of', n)

#!/usr/bin/env python3
"""Rebuild /products/searchartisans/ as a GreaterHeight Lab product page (Prototype Complete, Seeking Founding Client).
Keeps the 'In short' box and FAQ (amount figures removed at the owner's request). Content from the SearchArtisan v1.3 audit.
Screens are CSS renderings; a real capture saved at assets/images/products/searchartisans/screens/<name>.png replaces each one automatically."""
import re
src = open('_notes/build_digitalsiwes.py', encoding='utf-8').read()
head = src[:src.index('# ---- content')]
head = head.replace("PAGE = 'products/digitalsiwes/index.html'", "PAGE = 'products/searchartisans/index.html'")
head = head.replace("IMG = '../../assets/images/products/digitalsiwes/'", "IMG = '../../assets/images/products/searchartisans/'")
ns = {}
exec(compile(head, 'head', 'exec'), ns)
globals().update(ns)
ICON.update({
 'phone': '<rect x="7" y="2.5" width="10" height="19" rx="2"/><path d="M11 18.5h2"/>',
 'tool': '<path d="M14.5 6.5a4 4 0 0 0 5 5L10 21l-4-4 9.5-9.5z"/><path d="M13 5l2-2 6 6-2 2"/>',
 'wallet': '<rect x="3" y="6" width="18" height="14" rx="2"/><path d="M3 10h18M16 15h2"/>',
 'home': '<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10M10 20v-6h4v6"/>',
 'globe': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.5 3 14.5 0 18M12 3c-3 3.5-3 14.5 0 18"/>',
 'scale': '<path d="M12 3v18M6 21h12M5 7h14M5 7l-3 7a3.5 3.5 0 0 0 6 0zM19 7l-3 7a3.5 3.5 0 0 0 6 0z"/>',
})
def img(file, alt, w, h, lazy=True, wrapcls=''):
    return (f'<img src="{IMG}{file}" alt="{esc(alt)}" width="{w}" height="{h}" loading="{"lazy" if lazy else "eager"}" '
            f'onerror="this.style.visibility=\'hidden\'">')
SITE = 'https://searchartisan.com'

# ---- remove amount figures from the preserved blocks ------------------------------------
short = short.replace('Artisans subscribe for ₦2,000 a year to create a profile', 'Artisans subscribe annually to create a profile')
assert '₦' not in short
faq = faq.replace('How much does it cost artisans to join?', 'How do artisans join, and is there a fee?')
faq = faq.replace('Artisans subscribe for ₦2,000 per year. The subscription gives access', 'Artisans join through an annual subscription. The subscription gives access')
faq = faq.replace('and business support tools.</p>', 'and business support tools. Current terms are available from our team.</p>', 1) if 'Current terms are available' not in faq else faq
assert '₦' not in faq, 'amount left in FAQ'

EXTRA2 = r"""
/* SEARCHARTISANS LAB PAGE EXTRAS */
.btn-solid{display:inline-block;background:var(--cr);color:#fff;font-weight:700;font-size:.9rem;padding:.8rem 1.5rem;border-radius:10px;text-decoration:none;}
.btn-solid:hover{background:var(--wine);}
.btn-outline{display:inline-block;border:1.5px solid var(--forest);color:var(--forest);font-weight:700;font-size:.9rem;padding:.8rem 1.5rem;border-radius:10px;text-decoration:none;}
.btn-outline:hover{background:var(--forest);color:#fff;}
.link-row{display:flex;flex-wrap:wrap;gap:.75rem;margin-top:1.5rem;}
.note-box{margin-top:2rem;padding:1.1rem 1.4rem;border-left:4px solid var(--cr);background:var(--cr-pale);border-radius:0 12px 12px 0;font-size:.9rem;line-height:1.7;color:var(--txt-2);}
.stage-tag{display:inline-block;font-size:.72rem;font-weight:700;color:var(--forest);background:var(--teal-pale);border:1px solid rgba(0,90,60,.18);border-radius:999px;padding:.25rem .7rem;margin-bottom:.9rem;}
.lab-badge{display:inline-flex;align-items:center;gap:7px;background:var(--cr);color:#fff;border-radius:20px;padding:4px 12px;font-size:.68rem;font-weight:700;letter-spacing:.08em;text-transform:uppercase;margin-bottom:.8rem;}
.lab-status{display:inline-flex;align-items:center;gap:7px;background:rgba(151,239,201,.12);border:1px solid rgba(151,239,201,.3);color:var(--mint);border-radius:20px;padding:4px 14px;font-size:.72rem;font-weight:600;margin:0 0 1.4rem .5rem;}
.lab-status-dot{width:7px;height:7px;border-radius:50%;background:var(--mint);display:inline-block;animation:sa-blink 2.5s ease-in-out infinite;}
@keyframes sa-blink{0%,100%{opacity:1;}50%{opacity:.35;}}
@media(prefers-reduced-motion:reduce){.lab-status-dot{animation:none;}}
/* screens */
.shot{margin:0;}
.shot-frame{background:var(--white);border:1px solid var(--border);border-radius:16px;box-shadow:var(--sh-lg);overflow:hidden;}
.shot-chrome{display:flex;align-items:center;gap:.4rem;padding:.6rem .9rem;background:var(--forest-deep);}
.shot-chrome i{width:8px;height:8px;border-radius:50%;background:rgba(255,255,255,.35);display:block;}
.shot-chrome i:nth-child(2){background:rgba(151,239,201,.6);}
.shot-url{margin-left:.6rem;font-size:.68rem;color:rgba(255,255,255,.75);background:rgba(255,255,255,.1);border-radius:6px;padding:.15rem .6rem;}
.shot-screen{position:relative;background:#fff;overflow:hidden;}
.shot-img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:top left;background:#fff;}
.shot-screen.has-real .mk,.shot-screen.has-real .mk-ussd{display:none;}
.shot-screen.has-real .shot-img{position:static;height:auto;display:block;}
.shot-phone .shot-frame{max-width:270px;margin:0 auto;border:7px solid #1c1c1c;border-radius:32px;background:#1c1c1c;box-shadow:0 24px 60px rgba(0,0,0,.28);}
.shot-phone .shot-screen{border-radius:22px;}
.shot-phone-bar{display:flex;justify-content:space-between;padding:.35rem .9rem;font-size:.6rem;color:rgba(255,255,255,.75);background:#1c1c1c;}
.shot figcaption{margin-top:.9rem;font-size:.78rem;color:var(--txt-3);text-align:center;}
.mk{padding:.9rem;font-size:.7rem;color:var(--txt);display:flex;flex-direction:column;gap:.5rem;line-height:1.4;}
.mk b{font-weight:700;color:var(--forest-deep);}
.mk-h{font-size:.82rem;font-weight:700;color:var(--forest-deep);}
.mk-muted{color:var(--txt-3);font-size:.64rem;}
.mk-search{display:flex;gap:.4rem;}
.mk-input{flex:1;border:1px solid var(--border);border-radius:8px;padding:.4rem .6rem;color:var(--txt-3);background:#fff;}
.mk-btn{background:var(--cr);color:#fff;border-radius:8px;padding:.4rem .8rem;font-weight:700;}
.mk-card{border:1px solid var(--border);border-radius:10px;padding:.6rem .7rem;display:flex;gap:.6rem;align-items:center;justify-content:space-between;background:#fff;}
.mk-card>div:first-child{min-width:0;}
.mk-card small{display:block;color:var(--txt-3);font-size:.62rem;}
.mk-avatar{width:34px;height:34px;border-radius:50%;background:linear-gradient(135deg,var(--teal),var(--teal-glow));flex-shrink:0;}
.mk-grid2{display:grid;grid-template-columns:1fr 1fr;gap:.5rem;}
.mk-grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:.5rem;}
.mk-tile{aspect-ratio:4/3;border-radius:8px;background:linear-gradient(135deg,#cfe9dc,#e9d4d2);}
.mk-tile:nth-child(2n){background:linear-gradient(135deg,#d7ece3,#c9dfd2);}
.mk-kpi{border:1px solid var(--border);border-radius:10px;padding:.5rem .6rem;background:var(--teal-pale);}
.mk-kpi b{display:block;font-size:.9rem;}
.mk-bar{height:6px;background:#ECEAE4;border-radius:99px;overflow:hidden;margin-top:4px;}
.mk-bar i{display:block;height:100%;background:linear-gradient(90deg,var(--teal),var(--teal-glow));}
.mk-alert{border-left:3px solid var(--cr);background:var(--cr-pale);padding:.4rem .6rem;border-radius:0 8px 8px 0;color:var(--wine);font-weight:600;}
.mk-ok{border-left:3px solid var(--teal);background:var(--teal-pale);padding:.4rem .6rem;border-radius:0 8px 8px 0;color:var(--forest);font-weight:600;}
.mk .chip{font-size:.58rem;padding:.16rem .5rem;min-width:0;}
.mk-ussd{background:#0b1d14;color:#bff3d9;font-family:ui-monospace,Menlo,Consolas,monospace;padding:.9rem;font-size:.7rem;line-height:1.55;min-height:240px;white-space:pre-line;}
.mk-ussd .reply{color:#fff;border-top:1px dashed rgba(151,239,201,.35);margin-top:.5rem;padding-top:.4rem;}
.shot-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:2rem 1.75rem;margin-top:3rem;align-items:start;}
.shot-cap-title{font-size:.95rem;font-weight:700;color:var(--forest-deep);margin-top:1rem;text-align:left;}
.shot-cap-text{font-size:.82rem;color:var(--txt-2);line-height:1.6;margin-top:.3rem;text-align:left;}
.shot-split{display:grid;grid-template-columns:1fr 1.15fr;gap:3.5rem;align-items:center;}
.shot-split.flip{grid-template-columns:1.15fr 1fr;}
.shot-split.flip .shot-text{order:2;}
.shot-block{padding:4.5rem 0;}
.shot-block.alt{background:var(--bg-alt);}
/* feature architecture accordions */
.fa-list{margin-top:2.5rem;display:flex;flex-direction:column;gap:.8rem;}
.fa{border:1px solid var(--border);border-radius:14px;background:#fff;overflow:hidden;}
.fa summary{list-style:none;cursor:pointer;display:flex;align-items:center;gap:1rem;padding:1.1rem 1.4rem;}
.fa summary::-webkit-details-marker{display:none;}
.fa summary h3{font-size:1.02rem;margin:0;color:var(--forest-deep);}
.fa summary p{margin:.15rem 0 0;font-size:.82rem;color:var(--txt-3);}
.fa-ic{flex-shrink:0;width:42px;height:42px;border-radius:12px;background:var(--cr-pale);display:flex;align-items:center;justify-content:center;}
.fa-caret{margin-left:auto;width:10px;height:10px;border-right:2px solid var(--cr);border-bottom:2px solid var(--cr);transform:rotate(45deg);transition:transform .2s;flex-shrink:0;}
.fa[open] .fa-caret{transform:rotate(-135deg);}
.fa[open] summary{border-bottom:1px solid var(--border);}
.fa ul{list-style:none;margin:0;padding:1.2rem 1.4rem 1.4rem;display:grid;grid-template-columns:1fr 1fr;gap:.55rem 2rem;}
.fa li{position:relative;padding-left:1.25rem;font-size:.86rem;line-height:1.6;color:var(--txt-2);}
.fa li::before{content:'';position:absolute;left:0;top:.62rem;width:6px;height:6px;border-radius:50%;background:var(--teal-glow);}
.fa summary:focus-visible{outline:2px solid var(--cr);outline-offset:-2px;}
.ctx-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:1rem;margin-top:2rem;}
.ctx{border:1px solid var(--border);border-radius:12px;padding:1rem 1.1rem;background:#fff;}
.ctx h3{font-size:.92rem;margin:0 0 .3rem;color:var(--forest-deep);}
.ctx p{margin:0 0 .5rem;font-size:.8rem;color:var(--txt-2);line-height:1.55;}
.ctx small{font-size:.7rem;color:var(--txt-3);}
.pill-cloud{display:flex;flex-wrap:wrap;gap:.45rem;margin-top:1.25rem;}
.pill-cloud span{font-size:.74rem;font-weight:600;color:var(--forest);background:var(--teal-pale);border:1px solid rgba(0,90,60,.18);border-radius:999px;padding:.3rem .75rem;}
.pill-cloud.warn span{color:var(--wine);background:var(--cr-pale);border-color:rgba(140,13,12,.18);}
.sub-h{font-size:1.05rem;font-weight:700;color:var(--forest-deep);margin:2.25rem 0 .2rem;}
.gate-list{list-style:none;margin:1.25rem 0 0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:.6rem 2rem;}
.gate-list li{position:relative;padding-left:1.9rem;font-size:.88rem;line-height:1.6;color:var(--txt-2);}
.gate-list li::before{content:'';position:absolute;left:0;top:.3rem;width:1.05rem;height:1.05rem;border-radius:4px;border:2px solid var(--teal-glow);background:var(--teal-pale);}
@media(max-width:1000px){.shot-grid{grid-template-columns:1fr 1fr;}.ctx-grid{grid-template-columns:1fr 1fr;}}
@media(max-width:860px){.shot-split,.shot-split.flip{grid-template-columns:1fr;gap:2rem;}.shot-split.flip .shot-text{order:0;}.fa ul,.gate-list{grid-template-columns:1fr;}}
@media(max-width:620px){.shot-grid,.ctx-grid{grid-template-columns:1fr;}.shot-block{padding:3.5rem 0;}}
"""
d = d.replace('</style>', EXTRA2 + '</style>', 1)

def ext_btn(cls, text, path=''):
    return f'<a class="{cls}" href="{SITE}{path}" target="_blank" rel="noopener" aria-label="{esc(text)} (opens searchartisan.com in a new tab)">{esc(text)}</a>'
def ch(cls, label): return f'<span class="chip {cls}">{label}</span>'
def card(t, s, chip='', av=False):
    a = '<div class="mk-avatar"></div>' if av else ''
    return f'<div class="mk-card">{a}<div style="flex:1;"><b>{t}</b><small>{s}</small></div>{chip}</div>'
def tiles(n=3): return '<div class="mk-grid3">' + '<div class="mk-tile"></div>'*n + '</div>'
def kpi(v, l): return f'<div class="mk-kpi"><b>{v}</b>{l}</div>'
def bar(p): return f'<div class="mk-bar"><i style="width:{p}%"></i></div>'

SHOTS = {}   # name -> (kind, url, body, alt, caption-title, caption-text)
def S(name, kind, url, body, alt, title, text): SHOTS[name] = (kind, url, body, alt, title, text)

S('search-results', 'web', 'searchartisan.com/search', f'''<div class="mk">
<div class="mk-search"><div class="mk-input">Plumber</div><div class="mk-input">Ikeja, Lagos</div><div class="mk-btn">Search</div></div>
<div class="mk-muted">Filters: availability this week · assurance levels · language · team size</div>
{card('Adewale O. · Plumber', 'Ikeja · responds within a day · 38 completed jobs', ch('chip-ok','Identity checked'), True)}
{card('Okafor Plumbing Services', 'Maryland · team of 4 · business registered', ch('chip-sent','Business in review'), True)}
{card('Funmi A. · Plumber and tiler', 'Ojodu · Yoruba, English, Pidgin', ch('chip-draft','Phone verified'), True)}
</div>''', 'Search results screen listing plumbers in Ikeja with their verification levels', 'Search by trade, place and trust', 'Clients filter by trade, area and availability. Each result shows which checks the artisan has passed, not a single badge.')
S('artisan-profile', 'web', 'searchartisan.com/artisan/adewale-o', f'''<div class="mk">
<div class="mk-card"><div class="mk-avatar"></div><div style="flex:1;"><b>Adewale O.</b><small>Plumber · Ikeja, Lagos · member since 2026</small></div><div class="mk-btn">Request a quote</div></div>
<div class="mk-h">Verification, level by level</div>
<div class="mk-grid2"><div class="mk-ok">Phone: checked</div><div class="mk-ok">Identity: checked</div><div class="mk-card" style="padding:.35rem .6rem;">Business: not applicable</div><div class="mk-card" style="padding:.35rem .6rem;">Competence: not assessed</div></div>
<div class="mk-h">Portfolio</div>{tiles(3)}
<div class="mk-muted">Reviews are linked to completed jobs only.</div>
</div>''', 'Artisan profile screen with separate verification levels, portfolio and reviews', 'A profile that says what was checked', 'Phone, identity, business, association, qualification and competence checks are recorded separately with source, date and limits.')
S('quote-compare', 'web', 'searchartisan.com/requests/4821', f'''<div class="mk">
<div class="mk-card"><div><b>Request: kitchen sink repair</b><small>Ikeja · posted today · scope and photos attached</small></div>{ch('chip-sent','3 quotes')}</div>
<div class="mk-grid3">
<div class="mk-kpi"><b>Quote A</b>Includes parts<br>Visit Thursday<div class="mk-muted">Rated 4.8</div></div>
<div class="mk-kpi"><b>Quote B</b>Labour only<br>Visit Friday<div class="mk-muted">Rated 4.5</div></div>
<div class="mk-kpi"><b>Quote C</b>Includes parts<br>Visit Saturday<div class="mk-muted">New member</div></div></div>
<div class="mk-ok">Accepting a quote creates the booking and a work order with the agreed scope.</div>
</div>''', 'Request screen comparing three artisan quotes side by side', 'Compare quotes on scope, not only price', 'Clients describe the job once, receive quotes against the same scope and accept one, which becomes a booking and work order.')
S('job-evidence', 'phone', 'searchartisan.com/jobs/4821', f'''<div class="mk">
<div class="mk-h">Work order 4821</div>
{card('Arrival confirmed', 'Both parties confirmed', ch('chip-ok','Done'))}
{card('Work in progress', 'Evidence added', ch('chip-queued','Active'))}
<div class="mk-h">Evidence</div>{tiles(3)}
{card('Completion', 'Client confirmation next', ch('chip-draft','Next'))}
</div>''', 'Phone screen of a work order showing arrival confirmation, evidence photos and completion', 'Work evidence on the job record', 'Arrival confirmation, photographs and completion are attached to the work order and support payment, reviews and disputes.')
S('artisan-workspace', 'web', 'searchartisan.com/workspace', f'''<div class="mk">
<div class="mk-grid3">{kpi('6','Jobs this week')}{kpi('3','Quotes awaiting reply')}{kpi('2','Team members on site')}</div>
<div class="mk-h">Today</div>
{card('Kitchen sink repair · Ikeja', 'Assigned to Tunde · 10:00', ch('chip-ok','Booked'))}
{card('Bathroom pipe replacement · Maryland', 'Awaiting customer reply', ch('chip-queued','Quoted'))}
<div class="mk-grid2"><div class="mk-card"><div><b>Customers</b><small>Records and notes</small></div></div><div class="mk-card"><div><b>Equipment</b><small>Service dates</small></div></div></div>
</div>''', 'Artisan workspace dashboard showing jobs, quotes, team and customer records', 'A business workspace for the artisan', 'Services, scheduling, team members, customer records, expenses and equipment sit in one workspace.')
S('payments-ledger', 'web', 'searchartisan.com/payments', f'''<div class="mk">
<div class="mk-h">Job 4821: payment events</div>
{card('Payment initiated', 'Via payment provider', ch('chip-sent','Initiated'))}
{card('Provider confirmation received', 'Matched to ledger entry', ch('chip-ok','Reconciled'))}
{card('Fee recorded', 'Platform ledger', ch('chip-ok','Recorded'))}
{card('Payout to artisan', 'Provider settles to saved destination', ch('chip-queued','Pending'))}
<div class="mk-ok">Funds are held and settled by the regulated provider. The platform keeps the auditable record.</div>
</div>''', 'Payments screen showing ledger events reconciled with a payment provider', 'A ledger that reconciles with the provider', 'Every payment event, fee, refund and payout is recorded, and changes to payout destinations need step-up checks.')
S('dispute-case', 'web', 'searchartisan.com/support/cases/219', f'''<div class="mk">
<div class="mk-card"><div><b>Dispute 219: scope not completed</b><small>Opened by client · evidence window open</small></div>{ch('chip-queued','Under review')}</div>
<div class="mk-h">Timeline</div>
{card('Client raised the issue', 'Photos attached', ch('chip-draft','Logged'))}
{card('Artisan responded', 'Completion photos attached', ch('chip-draft','Logged'))}
{card('Reviewer decision', 'Reasons recorded', ch('chip-sent','Pending'))}
<div class="mk-ok">Either party can appeal. Restricted evidence is visible only to authorised reviewers.</div>
</div>''', 'Dispute case screen with timeline, evidence and appeal option', 'Disputes with a visible process', 'Evidence rules, reviewer decisions with reasons, and an appeal route apply to every contested job.')
S('ussd', 'phone', 'USSD session', '''<div class="mk-ussd">SearchArtisans
1. Register as artisan
2. My jobs
3. Confirm job complete
4. Language
5. Get help

<span class="reply">Reply: 3</span>
Job 4821: client says work is complete.
1. Confirm
2. Raise an issue</div>''', 'USSD menu on a basic phone for registration, job status and confirmations', 'USSD for simple, confirmed actions', 'USSD starts registration, checks status and confirms simple actions. It is not used for portfolios or long forms.')
S('agent-console', 'phone', 'Field agent app', f'''<div class="mk">
<div class="mk-alert">Acting on behalf of: Emeka T. (tailor)<br>Agent: A. Bello, ID visible to the user</div>
{card('Update service area', 'Needs the user to confirm', ch('chip-queued','Awaiting user'))}
<div class="mk-muted">Agents never collect passwords, PINs, one-time codes or payment credentials.</div>
{card('Step 2: user confirmation', 'Code sent to the user, read out by the user', ch('chip-draft','Next'))}
</div>''', 'Field agent screen showing acting on behalf of a user with required confirmation', 'Agent actions the user must confirm', 'Assisted actions show who is acting, require the user to confirm, and are logged and reconciled.')
S('safeguarding', 'web', 'searchartisan.com/admin/safeguarding (restricted)', f'''<div class="mk">
<div class="mk-alert">Restricted case. Access is limited, logged and reviewed.</div>
<div class="mk-card"><div><b>Concern raised: placement conditions</b><small>Programme learner · reporter identity protected</small></div>{ch('chip-queued','Triage')}</div>
<div class="mk-grid2"><div class="mk-card"><div><b>Referral</b><small>Protocol step 2</small></div></div><div class="mk-card"><div><b>Independent review</b><small>Required for serious cases</small></div></div></div>
<div class="mk-ok">Anti-retaliation protection applies to the reporter.</div>
</div>''', 'Restricted safeguarding case screen with triage, referral and review steps', 'Safeguarding as its own restricted workflow', 'Intake, triage, confidentiality, referral and independent review, with protection against retaliation.')
S('enterprise-maintenance', 'web', 'searchartisan.com/enterprise/sites', f'''<div class="mk">
<div class="mk-h">Site: Ikeja branch · Asset register</div>
{card('Generator set · Building A', 'Preventive service plan · warranty on file', ch('chip-ok','On plan'))}
{card('Air conditioning unit · Floor 2', 'Planned inspection due', ch('chip-queued','Due'))}
{card('Water pump · Basement', 'Breakdown reported · SLA clock running', ch('chip-fix','SLA active'))}
<div class="mk-muted">SLA clock pauses only for recorded reasons, such as waiting for site access.</div>
</div>''', 'Enterprise maintenance screen with asset register, service plans and SLA clock', 'Maintenance managed as a contract', 'Asset registers, planned maintenance, SLA clocks, contractor access and change approvals across many sites.')
S('programme-console', 'web', 'searchartisan.com/programmes/cohort-1', f'''<div class="mk">
<div class="mk-h">Programme: Skills cohort · Criteria version 2</div>
<div class="mk-grid3">{kpi('Intake','Applications received')}{kpi('Screening','Eligibility rules applied')}{kpi('Selection','Reviewers declared conflicts')}</div>
{card('Decision recorded with reasons', 'Applicant notified', ch('chip-ok','Recorded'))}
{card('Appeal received', 'Independent reviewer assigned', ch('chip-queued','Open'))}
<div class="mk-ok">Intake, screening, selection, approval and payment reconciliation are separate roles.</div>
</div>''', 'Government programme console with eligibility criteria version, decisions and appeals', 'Programmes with decisions that can be traced', 'Versioned criteria, conflict declarations, decision reasons, appeals and disbursement reconciliation.')
S('credentials', 'web', 'searchartisan.com/learning/placements', f'''<div class="mk">
<div class="mk-h">Apprentice placement · Learning agreement v2</div>
{card('Host workplace suitability', 'Checked before placement', ch('chip-ok','Passed'))}
{card('Supervisor eligibility and capacity', 'Recorded', ch('chip-ok','Passed'))}
{card('Assessment', 'Independent assessor assigned', ch('chip-sent','In progress'))}
{card('Credential reference', 'Issuer confirmation required', ch('chip-draft','Not issued'))}
<div class="mk-muted">Credentials name the authorised issuer. The platform does not confer qualifications.</div>
</div>''', 'Learning placement screen with suitability checks, assessment and issuer-confirmed credential', 'Apprenticeship with safeguards and issuers', 'Placement suitability, versioned learning agreements, independent assessment and issuer-confirmed credentials.')
S('insights', 'web', 'searchartisan.com/insights', f'''<div class="mk">
<div class="mk-h">National Artisan Insights · Dataset card</div>
<div class="mk-grid2">{kpi('Platform estimate','Dataset type')}{kpi('Method noted','Collection method')}</div>
<div class="mk-card"><div><b>Coverage</b><small>Population, trades and areas covered, with exclusions stated</small></div></div>
<div class="mk-card"><div><b>Quality</b><small>Missingness, sample size and suppression rules</small></div></div>
<div class="mk-card"><div><b>Limits</b><small>Known biases and how representative it is</small></div></div>
</div>''', 'Dataset card showing coverage, quality and limits for a published insight', 'Insights that state their limits', 'Every dataset carries coverage, method, quality and representativeness notes before it is published.')
S('identity-resolution', 'web', 'searchartisan.com/admin/registry', f'''<div class="mk">
<div class="mk-h">Identity resolution case</div>
<div class="mk-grid2"><div class="mk-card"><div><b>Record A</b><small>Phone ending 41</small></div></div><div class="mk-card"><div><b>Record B</b><small>Phone ending 87</small></div></div></div>
<div class="mk-card"><div><b>Match confidence</b><small>Manual review required in this band</small></div>{ch('chip-queued','Review')}</div>
<div class="mk-ok">History and prior identifiers are preserved. The person can challenge a false match.</div>
</div>''', 'Registry screen for duplicate review with match confidence and challenge route', 'Duplicate review and correction', 'Duplicate detection bands, manual review, appeal routes and preserved provenance through merges.')
S('mandate', 'phone', 'searchartisan.com/contributions', f'''<div class="mk">
<div class="mk-h">Contribution instruction</div>
{card('Recipient', 'Approved provider', ch('chip-ok','Authorised'))}
{card('Amount and frequency', 'Chosen and confirmed by you', ch('chip-draft','Yours'))}
{card('Start and stop', 'Change or cancel at any time', ch('chip-draft','Yours'))}
<div class="mk-ok">Nothing is deducted without your valid instruction and an approved provider.</div>
</div>''', 'Phone screen for a revocable contribution instruction with recipient and cancellation', 'Contributions the artisan controls', 'Specific, informed and revocable instructions, visible to the artisan, with history and fees shown.')

def shot(name, w=None):
    kind, url, body, alt, title, text = SHOTS[name]
    bar_ = ''
    if kind == 'web':
        bar_ = f'<div class="shot-chrome"><i></i><i></i><i></i><span class="shot-url">{esc(url)}</span></div>'
    else:
        bar_ = '<div class="shot-phone-bar"><span>9:41</span><span>●●●</span></div>'
    simg = f'<img class="shot-img" src="{IMG}screens/{name}.png" alt="{esc(alt)}" loading="lazy" onload="this.parentNode.classList.add(\'has-real\')" onerror="this.remove()">'
    return (f'<figure class="shot shot-{kind} reveal"><div class="shot-frame" role="img" aria-label="{esc(alt)}">{bar_}<div class="shot-screen" aria-hidden="true">{body}{simg}</div></div>'
            f'<figcaption>Illustrative screen, sample data</figcaption></figure>')
def shot_block(name, label, h, paras, bullets, flip=False, alt=False):
    kind, url, body, a, title, text = SHOTS[name]
    bl = ''.join(f'<li>{esc(b)}</li>' for b in bullets)
    textcol = (f'<div class="shot-text"><div class="section-label reveal">{label}</div>'
               f'<h2 class="section-title reveal" style="transition-delay:.08s;">{h}</h2>'
               + ''.join(f'<p class="reveal" style="transition-delay:.14s;">{esc(p)}</p>' for p in paras)
               + f'<ul class="check-list reveal" style="transition-delay:.2s;">{bl}</ul></div>')
    return (f'<section class="shot-block{" alt" if alt else ""}" aria-label="{esc(label)}"><div class="wrap"><div class="shot-split{" flip" if flip else ""}">'
            + (textcol + shot(name) if not flip else shot(name) + textcol) + '</div></div></section>\n\n')

audience = [
 ('tool', 'Artisans', 'Plumbers, electricians, carpenters, tailors, mechanics and builders get a professional profile with trade, service area, portfolio and client reviews, so a reputation builds beyond word of mouth.'),
 ('home', 'Homeowners and tenants', 'Find tradespeople for maintenance, renovation and repair by trade and location, and compare profiles, work samples and reviews before you call.'),
 ('briefcase', 'Developers and construction firms', 'Source specialist tradespeople for projects, with profiles and records that make shortlisting and comparison easier.'),
 ('building', 'Facility management companies', 'Build preferred supplier lists of rated artisans for multi-site maintenance, with structured work records behind each name.'),
 ('globe', 'Government and development agencies', 'Deliver programmes and understand artisan supply through aggregated, anonymised insight, with decision and audit controls built in.'),
 ('wallet', 'Financial institutions', 'Use consented, verified work history as one input when designing products for self-employed tradespeople. Lending decisions stay with the lender.'),
]
FA = [
 ('search', 'Marketplace and job lifecycle', 'Discovery to dispute on one transaction loop', [
  'Search and matching by trade, location and availability',
  'Job requests, leads and quotes against a shared scope',
  'Bookings and work orders with agreed scope and change orders',
  'Execution evidence: arrival confirmation, photographs, notes and completion',
  'Payment, refund and payout events tied to the job',
  'Reviews linked to completed jobs only',
  'Complaints and disputes with defined steps, evidence rules and appeal',
  'One canonical state machine for lead, request, quote, booking, work order, payment, refund, payout, complaint and dispute',
  'Rules for who can trigger each transition, including customer confirmation, provider confirmation, staff approval or dual control',
  'Timeouts, expiry, retries, cancellation windows, no-response handling and abandoned workflows',
  'Handling of disagreement over arrival, scope, completion, quality or payment',
  'Reassignment when an artisan is suspended, unavailable, unreachable or replaced',
  'Team-member substitution and subcontracting with customer notice and approval',
  'Clear fee and protection rules if a customer books outside the platform after discovery']),
 ('shield', 'Artisan identity, registry and verification', 'A person record separate from profile, business and membership', [
  'A canonical person record, kept distinct from artisan profile, business, membership and public listing',
  'Six verification levels: phone, identity, business, association, qualification and competence',
  'For every check: who performed it, source, date, method, confidence, scope, expiry and limitations',
  'Duplicate detection with confidence bands and manual review',
  'A route for people to challenge a false match, merged record or mistaken suspension',
  'Provenance and prior identifiers preserved through corrections and merges',
  'Record lifecycle states: provisional, active, restricted, dormant, deceased, duplicate-linked, disputed, suspended, revoked and archived',
  'Public-profile visibility kept separate from internal registry retention',
  'Reactivation and status restoration processes',
  'A named data steward, with rules on who may create, correct, link, merge, freeze, export and disclose records',
  'A governance model for the registry that is decided before national identity connectors are built']),
 ('eye', 'Trust, safety and safeguarding', 'Controls for clients, artisans, learners and apprentices', [
  'Arrival verification, scam reporting and fake-request controls',
  'Safety escalation and complaint handling',
  'Guarantors, references and character certificates used only where proportionate, with alternatives and appeal, never as universal barriers',
  'Age eligibility rules for each account and programme type',
  'Guardian consent and verification where the law requires it',
  'Detection and prevention of hazardous or prohibited work involving minors',
  'Workplace suitability assessment and supervisor eligibility, capacity and conduct requirements',
  'Restrictions on inappropriate one-to-one communication between adults and minors',
  'Safeguarding incident intake, triage, confidentiality, escalation and referral',
  'Anti-exploitation controls covering coercion, unpaid productive labour, withheld documents, harassment and unsafe accommodation',
  'Protection against retaliation, independent review of serious cases and restricted access to sensitive evidence',
  'A documented mandatory-reporting and referral protocol where it applies']),
 ('phone', 'Assisted access and field agents', 'Seven channels, each with defined capabilities and limits', [
  'USSD for registration, language choice, status checks and simple confirmations',
  'Voice (IVR) for guided help, status, reminders and call-backs, with caller authentication',
  'WhatsApp for guided conversations, notifications and evidence, with account-takeover safeguards',
  'Contact centre for assisted completion and exception handling, with attributable and auditable agent actions',
  'Field agents and service desks for onboarding, document capture and assisted recovery',
  'Mobile web and PWA for the full core marketplace and artisan workspace on low-end devices and unstable networks',
  'Optional native app for advanced workflows, never a prerequisite for essential services',
  'User confirmation of every consequential assisted action, with visible agent identity and "acting on behalf of" state',
  'Agents never collect passwords, PINs, one-time codes or payment credentials',
  'Agent device registration, access expiry and remote revocation',
  'Daily reconciliation of agent-captured records, random quality checks and independent call-backs',
  'An agent complaint and whistleblowing channel, outage and failover procedures, and a route to dispute unauthorised actions']),
 ('wallet', 'Payments, finance and economic inclusion', 'Platform ledger, regulated partners', [
  'Payment provider abstraction and an auditable platform ledger',
  'Refunds, fees, settlement and payouts, with platform ledger entries kept apart from provider-held balances',
  'Referrals to pensions, insurance, credit and equipment finance through regulated partners',
  'Open banking only where participant status, approvals and customer permission allow',
  'A financial role classification for every journey: directory, referral channel, technical provider, data recipient, payment facilitator, agent or intermediary',
  'Partner authorisation records covering licence, permitted products, territories and review dates',
  'No product is activated only because a partner record exists',
  'Contribution instructions that are specific, informed and revocable, showing amount, frequency, recipient, fees, start and stop dates and history',
  'Explicit confirmation before any contribution instruction changes',
  'Handling of failed deductions, reversals, refunds and provider disputes',
  'A platform score never presented as a lender\'s credit decision',
  'Data-sharing scope, purpose, duration, recipient, onward sharing and withdrawal defined for each journey']),
 ('scale', 'Government and public programmes', 'Public money and public benefit, with oversight', [
  'Programme sponsor, fund owner, delivery owner and accountable approving authority',
  'Versioned eligibility criteria and selection methodology',
  'Conflict-of-interest declarations for reviewers and programme staff',
  'Separation of intake, eligibility screening, selection, approval and payment reconciliation',
  'Decision reasons and applicant appeal',
  'An audit trail for criteria changes and exceptions',
  'Beneficiary identity and duplicate-benefit checks for a lawful purpose',
  'Procurement and vendor selection controls',
  'Disbursement reconciliation against approved beneficiaries and milestones',
  'Fraud allegation, whistleblowing and investigation workflow',
  'Public reporting that separates inputs, outputs, outcomes and impact',
  'Programme closure, record retention and independent evaluation']),
 ('building', 'Enterprise maintenance and assets', 'Maintenance as a contract, not a pile of jobs', [
  'A customer-owned asset register with site, building, room, equipment and component identifiers',
  'Asset condition, warranty, service history and criticality',
  'Preventive maintenance plans and service intervals',
  'Inspection forms and statutory inspection evidence where relevant',
  'Service-level clocks with defined start, stop and pause reasons',
  'Planned and unplanned work, and parts and materials reservation, use and returns',
  'Contractor access permits and site safety induction',
  'Change control and variation approvals',
  'Recurring invoice and contract billing rules',
  'Contract renewal, expiry and exit',
  'Vendor substitution and continuity']),
 ('cap', 'Learning, apprenticeship and credentials', 'Work-based learning with safeguards and issuers', [
  'Learner age and eligibility rules for each pathway',
  'Host-workplace suitability and supervisor capacity checks',
  'Versioned learning agreements with sign-off',
  'Stipend, allowance and expense rules where they apply',
  'Safeguarding and grievance response times',
  'Evidence ownership, consent, portability and retention rules',
  'Assessor independence and conflict-of-interest controls',
  'Recognition of prior learning for artisans with informal learning histories',
  'Credential records that name the authorised issuer and verification source',
  'Handling for credential correction, suspension and revocation',
  'Learner withdrawal, transfer and placement-failure processes',
  'Outcome follow-up with consent and retention controls']),
 ('chart', 'National Artisan Insights and open data', 'Platform insight, labelled as such', [
  'Datasets labelled as platform insight, not official statistics, unless a formal partnership justifies more',
  'Disclosure of population covered, exclusions, collection method and source systems',
  'Period covered, last refresh, geographic and trade coverage',
  'Missingness, data-quality indicators, sample size and suppression rules',
  'Definitions, calculation method, known biases and limits to representativeness',
  'Dataset versioning, reproducibility and publication rollback',
  'Indicative price guidance based on enough comparable observations, designed to avoid price coordination']),
 ('lock', 'Privacy, security and account protection', 'Evidence of operation, not only a list of controls', [
  'A record for each processing activity: purpose, lawful basis, data categories, recipients, retention, transfers and security controls',
  'A lawful basis decided for each purpose, with consent used where it is the right basis and withdrawable',
  'Data protection impact assessment decisions and a data-subject request process',
  'Protection against SIM swap, number reassignment, lost devices and account takeover',
  'Account recovery that is never weaker than sign-in, with step-up checks and cooling-off for sensitive changes',
  'Notification to the previous contact channel where safe, and revocation of sessions after compromise',
  'Just-in-time privileged access with approval and expiry, and break-glass access with immediate alerting and review',
  'Separation of duties for verification, payout, refund, dispute, programme selection and assessment',
  'Restricted access to safeguarding and identity evidence, export monitoring and periodic access recertification',
  'Staff and agent offboarding with immediate access revocation']),
 ('users', 'Governance, continuity and operations', 'Accountable people, not only admin screens', [
  'Public-interest governance and independent oversight, defined with clear authority and limits',
  'Clear roles for data controllers, processors and registry operation',
  'Continuity, escrow, step-in and exit arrangements',
  'A conflict-of-interest and gifts policy, and a whistleblowing and anti-retaliation policy',
  'A safeguarding policy and referral protocol',
  'A public reporting and transparency standard',
  'A policy and control register with owner, approver, version and evidence',
  'Accountable teams and service levels for registry stewardship, verification, support, trust and safety, safeguarding and financial operations',
  'Accountable teams for partners, data protection, security operations, programmes, learning, data quality and continuity',
  'Regulatory change monitoring with applicability reviews and evidence owners']),
 ('sliders', 'Architecture and integration standards', 'Built to be operated and audited', [
  'Thirteen bounded contexts with explicit ownership, interfaces and data rules',
  'A named system of record for each core entity, with no duplicate masters',
  'A tenant model with data isolation and controlled cross-tenant and operator access',
  'Person, login account, organisation, membership, profile, credential and verification assertion kept separate',
  'Event standards: naming, schema versioning, idempotency, ordering, replay and dead-letter handling',
  'API standards: authentication, scopes, pagination, rate limits, errors, versioning, deprecation and partner certification',
  'Separate transactional, search, media, audit and analytics stores with retention ownership',
  'Security architecture: trust boundaries, secrets, encryption, key management, threat modelling and testing',
  'Resilience: service objectives, recovery objectives, failover, backup restoration and degraded-mode behaviour',
  'A workload model for artisans, sessions, searches, jobs, payments, media, messaging and batch loads before any scale claim is made']),
]
ctx = [
 ('Identity and Access', 'Authentication, person identity, recovery, roles, memberships and sessions'),
 ('Artisan Registry and Trust', 'Artisan and business records, verification assertions and identity resolution'),
 ('Discovery and Marketplace', 'Search, matching, requests, leads, quotes and bookings'),
 ('Work Management', 'Work orders, assignments, evidence, change orders and completion'),
 ('Payments and Ledger', 'Payment intents, provider events, ledger, refunds, fees, settlement and payouts'),
 ('Business Operations', 'Artisan CRM, services, team, expenses and equipment'),
 ('Enterprise Contracts', 'Sites, contracts, SLAs, assets and maintenance plans'),
 ('Learning and Credentials', 'Programmes, cohorts, logbooks, assessments and credential references'),
 ('Government Programmes', 'Sponsors, eligibility, selection, beneficiaries and disbursement oversight'),
 ('Partner and Channel Operations', 'Integrations, field agents, outlets and channel sessions'),
 ('Support, Safety and Redress', 'Complaints, disputes, safeguarding, fraud reports and appeals'),
 ('Data and Intelligence', 'Metrics, datasets, lineage, disclosure controls and reporting'),
 ('Governance and Compliance', 'Policy, obligations, consent, impact assessments, audit and retention'),
]
objects = ['Identity assertion', 'Identity resolution case', 'Account recovery case', 'Access grant and delegation', 'Agent action', 'Safeguarding case', 'Workplace risk assessment', 'Consent receipt', 'Data disclosure request', 'Regulatory obligation', 'Partner authorisation', 'Contribution mandate', 'Financial product offer', 'Asset and location', 'Maintenance plan and SLA clock', 'Programme decision', 'Published metric and dataset version', 'Policy version and control evidence', 'Incident and post-mortem', 'Channel capability']
abuse = ['Fake artisan and impersonation', 'Fake customer and malicious request', 'Agent collusion and fabricated registration', 'SIM swap and account takeover', 'Fake payment alerts', 'Payout destination substitution', 'Refund and chargeback abuse', 'Review manipulation', 'Identity-document theft', 'Insider browsing and data export', 'Malicious uploads', 'API credential compromise', 'Partner webhook replay or spoofing', 'Programme beneficiary manipulation', 'Credential forgery', 'Safeguarding report retaliation', 'Price manipulation and coordinated behaviour']
gov_docs = ['National platform governance and stewardship framework', 'Public-interest charter', 'Data ownership and controller matrix', 'Data disclosure policy', 'Continuity, escrow and exit agreement', 'Independent oversight terms of reference', 'Conflict-of-interest and gifts policy', 'Whistleblowing and anti-retaliation policy', 'Safeguarding policy and referral protocol', 'Public reporting and transparency standard']
readiness = [('R0 Concept', 'Opportunity only, no confirmed partner or access', 'chip-draft'), ('R1 Partner identified', 'Institution identified, no agreement or access', 'chip-draft'), ('R2 Agreement in progress', 'Legal and commercial terms under discussion', 'chip-queued'), ('R3 Sandbox access', 'Documentation and test credentials available', 'chip-sent'), ('R4 Production authorised', 'Signed agreement, approvals and credentials confirmed', 'chip-ok'), ('R5 Operationally proven', 'Monitoring, reconciliation and support tested in production', 'chip-ok')]
regs = [
 ('Data protection', 'Whether SearchArtisans must register as a data controller or processor of major importance depends on a documented applicability assessment of its actual processing, with Nigerian privacy counsel review.'),
 ('Open banking', 'Any use is conditional on the right participant role, registration or accreditation, customer permissions, API availability and current central bank requirements.'),
 ('Identity verification', 'National identity verification is a formal integration and authorisation dependency, with written request and approval before credentials are issued.'),
 ('Digital lending', 'The role of every lending partner, intermediary and ancillary provider is assessed before a lending journey is activated.'),
]
stages = [
 ('Foundation', 'Domain register, bounded contexts, identity and tenant model, core state machines, privacy roles, threat model and integration inventory, agreed before broad build.'),
 ('Controlled marketplace pilot', 'Onboarding, taxonomy, search, profiles with scoped verification, requests, quotes, bookings, evidence, one approved payment mode, reviews, support, recovery and basic trust and safety.'),
 ('Artisan business and reliability', 'Team and scheduling tools, reconciliation and payout operations, field-agent controls, low-bandwidth workflows, load testing, restoration tests and incident drills.'),
 ('Institutional and enterprise pilots', 'Enterprise contracts, sites and assets, selected programme pilots with decision and appeal workflows, partner portal and certified integrations.'),
 ('Learning and credential ecosystem', 'Approved training providers, apprenticeship and work-based learning pilots, safeguarding and suitability controls, assessment, recognition of prior learning and issuer-confirmed credentials.'),
 ('National registry and public-interest services', 'Expanded identity resolution and stewardship, formal governance and custodian arrangements, data coverage reporting, approved government integrations and governed open datasets.'),
 ('Financial inclusion and advanced services', 'Regulated partner referrals, contribution mandates, open banking where permitted, credit and equipment finance referrals, diaspora projects and disaster mobilisation.'),
]
gates = ['Critical user journeys pass end-to-end testing', 'No unresolved critical security findings', 'Payment and ledger reconciliation is proven', 'Identity and verification errors have measured handling and appeal paths', 'Support meets agreed response targets', 'Dispute and safety escalation are staffed and tested', 'Backup restoration and incident response have been exercised', 'Load and failure tests meet agreed service objectives', 'Data protection notices, records and processor arrangements are approved', 'Partner integrations have production authority and operational support', 'Users can export or recover their records under approved policy', 'Pilot metrics show repeat usage, not only registrations']
decisions = [
 ('Pilot scope', 'Which geography, trade mix and customer segment prove the transaction loop first.'),
 ('Transaction model', 'Whether the platform mediates the job and payment, or tracks the job while payment is made directly, and which fees each party sees.'),
 ('Verification minimums', 'The minimum assurance for publishing a profile and for each higher-risk trade.'),
 ('Channels and funding', 'Which channels are launch-critical, and who funds their running costs.'),
 ('Roles and authority', 'Who is controller, who operates the registry and who owns programme decisions and funds.'),
 ('Partners and access', 'Which integrations have production access, and which financial roles are out of scope.'),
]
fit = [
 ('scale', 'A programme sponsor', 'A government body, development agency or donor that wants a controlled pilot for artisan programmes with audit and appeal built in.'),
 ('building', 'An enterprise or facilities operator', 'An organisation with many sites that wants asset-based maintenance delivered through verified artisans.'),
 ('wallet', 'A financial or insurance partner', 'A regulated provider that wants consented, evidence-based access to self-employed tradespeople.'),
 ('users', 'A trade association or training network', 'A body that can onboard artisans, run assisted channels and anchor apprenticeship pilots.'),
]
steps = [
 ('Scope the pilot', 'We agree the geography, trades, segment, success measures and the partners that are in or out of scope for the first release.'),
 ('Confirm roles and approvals', 'Controller and operator roles, partner authorisations and the integrations needed for the pilot are confirmed before any feature depends on them.'),
 ('Run the controlled pilot', 'The core loop runs with real artisans and clients, with support, safety and reconciliation staffed and observed.'),
 ('Pass the gates, then widen', 'Wider rollout follows only when the exit gates have been met, and capabilities are added in the staged order.'),
]
community = 'Growth on SearchArtisans is community-driven. Every registered artisan can refer colleagues, and referral rewards recognise the artisans who bring others onto the platform. Trade associations, vocational training centres and community leaders can become formal referral partners.'

out = []; A = out.append
A('''<nav class="breadcrumb-bar" aria-label="Breadcrumb">
    <div class="breadcrumb-inner">
      <a href="/">Home</a>
      <span class="breadcrumb-sep" aria-hidden="true">›</span>
      <a href="/what-we-do/">What We Do</a>
      <span class="breadcrumb-sep" aria-hidden="true">›</span>
      <a href="/products/">Products &amp; Solutions</a>
      <span class="breadcrumb-sep" aria-hidden="true">›</span>
      <span aria-current="page">SearchArtisans</span>
    </div>
  </nav>

  <main id="main-content">
''')
A(f'''    <section class="product-hero" aria-labelledby="hero-heading">
      <div class="product-hero-bg">
        <img src="{IMG}searchartisans-hero.jpg" alt="A Nigerian tradesperson and a client discussing a job" width="1920" height="1080" loading="eager" onerror="this.onerror=function(){{this.style.visibility='hidden'}};this.src='{IMG}hero-bg.jpg'">
      </div>
      <div class="product-hero-overlay"></div>
      <div class="product-hero-content">
        <div><span class="lab-badge">GreaterHeight Lab &middot; Workforce &amp; Marketplaces</span><span class="lab-status"><span class="lab-status-dot"></span> Prototype Complete &middot; Seeking Founding Client</span></div>
        <h1 id="hero-heading" class="reveal">Find, hire and grow with Nigeria's skilled tradespeople.</h1>
        <p class="product-hero-lead reveal" style="transition-delay:.08s;">SearchArtisans is a Nigerian directory and business platform that connects skilled tradespeople with homes, businesses and organisations, and is building the trusted work records that help artisans get found, win work and reach finance. The prototype is complete and ready for a founding client.</p>
        <div class="hero-cta-row reveal" style="transition-delay:.16s;">
          <a href="/contact/" class="btn-hero-primary">Become a Founding Client</a>
          <a href="#screens" class="btn-hero-ghost">View Prototype Screens</a>
        </div>
        <div class="hero-chips reveal" style="transition-delay:.24s;">
          <span class="hero-chip">Scoped verification</span>
          <span class="hero-chip">Seven access channels</span>
          <span class="hero-chip">Safeguarding built in</span>
          <span class="hero-chip">Pilot-led rollout</span>
        </div>
      </div>
    </section>

''')
A(short + '\n')
# what we prototyped
A(f'''    <section class="split-section bg-alt" aria-labelledby="more-heading">
      <div class="wrap">
        <div class="split-grid">
          <div class="split-image ds-img reveal">
            {img('searchartisans-artisan.jpg', 'Nigerian carpenter showing a finished wardrobe to a client in a Lagos home while the client looks at photos on a phone', 800, 600)}
          </div>
          <div class="split-content">
            <div class="section-label reveal">What Our Team Prototyped</div>
            <h2 id="more-heading" class="section-title reveal" style="transition-delay:.08s;">Skilled work is everywhere. Trusted records of it are not.</h2>
            <p class="reveal" style="transition-delay:.16s;">Most artisans in Nigeria are found by word of mouth, and their reputation stops where their network ends. Clients take a risk each time they hire, because there is no portable record of who did what, how well, and for whom.</p>
            <p class="reveal" style="transition-delay:.22s;">Our Lab team has built a complete prototype that gives each artisan a structured profile, runs the whole job from request to review, and records trust, safety and money events in a way that can be audited. Aggregated, anonymous data can later inform workforce planning and access to credit.</p>
            <p class="reveal" style="transition-delay:.28s;"><strong>We are looking for a founding client</strong> to shape the first pilot with us: an organisation that wants to prove the model in a defined area and trade mix before it scales.</p>
            <div class="link-row reveal" style="transition-delay:.32s;"><a class="btn-solid" href="/contact/">Talk to our team</a>{ext_btn('btn-outline', 'Visit searchartisan.com')}</div>
          </div>
        </div>
      </div>
    </section>

''')
# audience
A('''    <section class="audience-section" aria-labelledby="audience-heading">
      <div class="wrap">
        <div class="section-label reveal">Who It Is For</div>
        <h2 id="audience-heading" class="section-title reveal" style="transition-delay:.08s;">One platform for the people who do the work and the people who need it done.</h2>
        <p class="section-lead reveal" style="transition-delay:.16s;">Artisans, households, businesses, agencies and lenders all depend on the same thing: a reliable record of who can do what, and how well they did it.</p>
        <div class="audience-grid">
''')
for i, (ic, t, p) in enumerate(audience):
    A(f'''          <div class="audience-card reveal"{delay(i % 3)}>
            {icon(ic)}
            <h3>{esc(t)}</h3>
            <p>{esc(p)}</p>
          </div>
''')
A('        </div>\n      </div>\n    </section>\n\n')
# screens intro
A('''    <section class="demo-section" id="screens" aria-labelledby="screens-heading" style="padding-bottom:1rem;">
      <div class="wrap">
        <div class="section-label reveal">Prototype Screens</div>
        <h2 id="screens-heading" class="section-title reveal" style="transition-delay:.08s;">See the platform, screen by screen.</h2>
        <p class="section-lead reveal" style="transition-delay:.16s;">Follow a job from search to settlement, then look beyond the marketplace at the controls that make a national artisan platform safe to run. Screens show sample data.</p>
      </div>
    </section>

''')
A(shot_block('search-results', 'Discovery', 'Find the right artisan by trade, place and trust.', ['Clients search by trade and location, filter by availability and language, and see at a glance which checks each artisan has passed.', 'Results never collapse everything into a single "verified" tick. A client sees what was checked, and what was not.'], ['Search and matching by trade, location and availability', 'Language and team-size filters', 'Assurance levels shown on every result'], alt=True))
A(shot_block('artisan-profile', 'Profiles and verification', 'A profile that shows what was checked and what was not.', ['Every check records who performed it, the source, the date, the method, its scope and its limits. A phone check does not imply an identity check, and neither implies competence.'], ['Six separate verification levels', 'Portfolio of work and reviews linked to completed jobs', 'Provenance preserved through corrections and merges'], flip=True))
A(shot_block('quote-compare', 'Requests and quotes', 'Describe the job once. Compare quotes on the same scope.', ['Clients post one request with photos and scope. Artisans reply with quotes against that scope, and the accepted quote becomes a booking and a work order.', 'Substitutions, subcontracting and cancellations follow stated rules, with customer notice and approval.'], ['Quotes compared on scope, timing and track record', 'Booking and work order created from the accepted quote', 'Cancellation windows and no-response handling'], alt=True))
A(shot_block('job-evidence', 'Work and evidence', 'The job record becomes the evidence.', ['Arrival confirmation, photographs and completion sit on the work order. That record supports payment, reviews and, when needed, a dispute.'], ['Arrival and completion confirmation by both parties', 'Change orders and reassignment when an artisan becomes unavailable', 'Evidence rules for visibility, retention and appeal'], flip=True))
A(shot_block('artisan-workspace', 'Business tools', 'A workspace that helps artisans run the business.', ['Beyond being found, artisans need to schedule, track customers and manage a team. The workspace keeps these in one place so the work record builds naturally.'], ['Services, scheduling and dispatch', 'Customer records, expenses and equipment', 'Team members and subcontractors'], alt=True))
A(shot_block('payments-ledger', 'Payments and ledger', 'Money events that reconcile, with funds held by regulated providers.', ['The platform records every payment event, fee, refund and payout in an auditable ledger. Funds are held and settled by the regulated provider.'], ['Reconciliation against provider events', 'Step-up checks before a payout destination changes', 'Refund, chargeback and failed-payment handling'], flip=True))
A(shot_block('dispute-case', 'Complaints and disputes', 'When something goes wrong, the process is visible.', ['Disputes follow defined states with an evidence window, reasoned decisions and an appeal route. Restricted evidence is visible only to authorised reviewers.'], ['Reviewer decisions with recorded reasons', 'Appeal for both parties', 'Evidence admissibility, retention and visibility rules'], alt=True))
# gallery
A('''    <section class="demo-section" aria-labelledby="beyond-heading" style="background:var(--white);">
      <div class="wrap">
        <div class="section-label reveal">Beyond the Marketplace</div>
        <h2 id="beyond-heading" class="section-title reveal" style="transition-delay:.08s;">The controls behind a platform people can trust.</h2>
        <p class="section-lead reveal" style="transition-delay:.16s;">Assisted access, safeguarding, public programmes, enterprise maintenance, credentials and insights each have their own screens and their own rules.</p>
        <div class="shot-grid">
''')
for n in ['ussd', 'agent-console', 'mandate', 'safeguarding', 'enterprise-maintenance', 'programme-console', 'credentials', 'insights', 'identity-resolution']:
    kind, url, body, alt, title, text = SHOTS[n]
    A(f'<div>{shot(n)}<div class="shot-cap-title">{esc(title)}</div><div class="shot-cap-text">{esc(text)}</div></div>\n')
A('''        </div>
      </div>
    </section>

''')
# assisted access photo split
A(f'''    <section class="split-section bg-alt" aria-labelledby="access-heading">
      <div class="wrap">
        <div class="split-grid">
          <div class="split-image ds-img reveal">
            {img('searchartisans-channels.jpg', 'Field agent helping a tailor register on a tablet outside a market stall while the tailor reviews the details', 800, 600)}
          </div>
          <div class="split-content">
            <div class="section-label reveal">Assisted Access</div>
            <h2 id="access-heading" class="section-title reveal" style="transition-delay:.08s;">Designed for people who cannot count on a smartphone.</h2>
            <p class="reveal" style="transition-delay:.16s;">A national platform cannot assume smartphone ownership, cheap data or constant connectivity. Each channel does what it does well, and no channel pretends to do everything. USSD starts registration and confirms simple actions. It is not used for rich portfolios or long forms.</p>
            <p class="reveal" style="transition-delay:.22s;">Assistance is useful only when it is accountable. Every consequential action taken for a user needs that user's confirmation, and agents are identifiable, time-limited and reconciled daily.</p>
          </div>
        </div>
      </div>
    </section>

''')
# stats
A('''    <section class="stats-band" aria-label="Platform scope">
      <div class="wrap">
        <div class="stats-grid">
          <div class="stat-item reveal"><div class="stat-num">13</div><div class="stat-label">Bounded contexts in the proposed architecture, each owning its records</div></div>
          <div class="stat-item reveal" style="transition-delay:.08s;"><div class="stat-num">6</div><div class="stat-label">Verification levels, shown separately and never merged</div></div>
          <div class="stat-item reveal" style="transition-delay:.16s;"><div class="stat-num">17</div><div class="stat-label">Abuse cases in the threat-model scope</div></div>
          <div class="stat-item reveal" style="transition-delay:.24s;"><div class="stat-num">12</div><div class="stat-label">Exit gates before a pilot is widened</div></div>
        </div>
      </div>
    </section>

''')
# feature architecture accordions
A('''    <section class="features-section" id="features" aria-labelledby="fa-heading">
      <div class="wrap">
        <div class="section-label reveal">Platform Feature Architecture</div>
        <h2 id="fa-heading" class="section-title reveal" style="transition-delay:.08s;">Twelve capability groups, defined for the pilot.</h2>
        <p class="section-lead reveal" style="transition-delay:.16s;">The platform's specified scope, grouped by capability, including the controls each capability must meet before it goes live. Open a group to see what it covers.</p>
        <div class="fa-list">
''')
for i, (ic, t, sub, items) in enumerate(FA):
    li = ''.join(f'<li>{esc(x)}</li>' for x in items)
    A(f'''          <details class="fa"{' open' if i == 0 else ''}>
            <summary><span class="fa-ic">{svg(ICON[ic])}</span><div><h3>{esc(t)}</h3><p>{esc(sub)}</p></div><span class="fa-caret" aria-hidden="true"></span></summary>
            <ul>{li}</ul>
          </details>
''')
A('        </div>\n        <div class="note-box reveal">This section sets out the platform\'s specified scope and the controls it requires. It is not a statement that every control is already operating. Each capability is switched on in stages, after its owner, partner authority and evidence are in place.</div>\n      </div>\n    </section>\n\n')
# trust photo + insights photo + finance photo (lighter, woven)
A(f'''    <section class="split-section" aria-labelledby="fin-heading">
      <div class="wrap">
        <div class="split-grid">
          <div class="split-content">
            <div class="section-label reveal">Capital and Financial Access</div>
            <h2 id="fin-heading" class="section-title reveal" style="transition-delay:.08s;">A work history that can open doors to finance.</h2>
            <p class="reveal" style="transition-delay:.16s;">Self-employed artisans are often invisible to lenders because they have no formal record. SearchArtisans builds one, with the artisan's consent, and keeps the lines between platform and regulated provider clear. Lending decisions stay with the lender, and a platform score is never presented as a credit decision.</p>
            <p class="reveal" style="transition-delay:.22s;">Financial journeys are activated one at a time, only after the provider's authority and the platform's role have been confirmed.</p>
          </div>
          <div class="split-image ds-img reveal" style="transition-delay:.08s;">
            {img('searchartisans-finance.jpg', 'Artisan and a financial institution officer reviewing a printed work history at a desk in a bank branch office', 800, 600)}
          </div>
        </div>
      </div>
    </section>

    <section class="split-section bg-alt" aria-labelledby="trust-heading">
      <div class="wrap">
        <div class="split-grid">
          <div class="split-image ds-img reveal">
            {img('searchartisans-trust.jpg', 'Support team member at a desk in a Lagos office reviewing a verification case on a monitor while on a call', 800, 600)}
          </div>
          <div class="split-content">
            <div class="section-label reveal">Trust and Operations</div>
            <h2 id="trust-heading" class="section-title reveal" style="transition-delay:.08s;">A feature is complete when a team owns it.</h2>
            <p class="reveal" style="transition-delay:.16s;">An admin screen does not make a service. Each capability needs an accountable team, a process, an authority, training, a service level, an escalation path and an evidence trail. That standard applies to verification, support, safeguarding, finance, partners and security alike.</p>
          </div>
        </div>
      </div>
    </section>

''')
# architecture: contexts
A('''    <section class="audience-section" aria-labelledby="arch-heading">
      <div class="wrap">
        <div class="section-label reveal">Architecture</div>
        <h2 id="arch-heading" class="section-title reveal" style="transition-delay:.08s;">A thirteen-context architecture, one owner for every record.</h2>
        <p class="section-lead reveal" style="transition-delay:.16s;">The proposed architecture divides the platform into thirteen bounded contexts. Each owns its records and exposes interfaces. A context can start as a module in one deployable application, and it keeps explicit ownership, interfaces and data rules from day one. Data is shared by reference and event, never by duplicate masters.</p>
        <div class="ctx-grid">
''')
for t, p in ctx:
    A(f'          <div class="ctx reveal"><h3>{esc(t)}</h3><p>{esc(p)}</p></div>\n')
A('''        </div>
        <h3 class="sub-h reveal">Twenty core objects with owner, lifecycle, provenance and retention</h3>
        <div class="pill-cloud reveal">''')
for o in objects: A(f'<span>{esc(o)}</span>')
A('''</div>
      </div>
    </section>

''')
# readiness + abuse
A(f'''    <section class="demo-section" aria-labelledby="ready-heading">
      <div class="wrap">
        <div class="section-label reveal">Integration and Security</div>
        <h2 id="ready-heading" class="section-title reveal" style="transition-delay:.08s;">Nothing is shown as available until it is actually authorised.</h2>
        <p class="section-lead reveal" style="transition-delay:.16s;">Every external integration carries a readiness record covering purpose, legal basis, partner authority, access, data fields, consent, limits, failure handling, reconciliation, exit plan and a named owner.</p>
        <div class="demo-grid">
          <figure class="demo-card reveal"><div class="demo-bar"><span class="demo-dot"></span><span class="demo-dot"></span><span class="demo-dot"></span><span class="demo-title">Integration readiness levels</span></div>
''')
for t, s_, c in readiness:
    A(f'<div class="demo-row"><div>{esc(t)}<small>{esc(s_)}</small></div><span class="chip {c}">{t.split()[0]}</span></div>')
A(f'''<div class="demo-note">A feature that depends on R0 to R2 is never presented as available for launch.</div></figure>
          <div class="reveal" style="transition-delay:.08s;">
            <h3 class="sub-h" style="margin-top:0;">Abuse cases the threat model covers</h3>
            <p style="font-size:.88rem;color:var(--txt-2);line-height:1.6;margin:.3rem 0 0;">For each: actor, asset, attack path, prevention, detection, response, owner and residual risk.</p>
            <div class="pill-cloud warn">''')
for a_ in abuse: A(f'<span>{esc(a_)}</span>')
A('''</div>
          </div>
        </div>
      </div>
    </section>

''')
# regulatory
A('''    <section class="outcomes-section" aria-labelledby="reg-heading">
      <div class="wrap">
        <div class="section-label reveal">Regulatory Dependencies</div>
        <h2 id="reg-heading" class="section-title reveal" style="transition-delay:.08s;">We plan around the rules, and we do not assume them away.</h2>
        <p class="section-lead reveal" style="transition-delay:.16s;">These are design dependencies, not legal conclusions. Each is confirmed with competent Nigerian counsel and with the relevant authority before the related feature is switched on, and again whenever the product, partner model or law changes.</p>
        <div class="outcomes-grid">
''')
for i, (t, p) in enumerate(regs):
    A(f'''          <div class="outcome-card reveal"{delay(i % 3)}>
            <div class="outcome-num" style="font-size:1.4rem;">{esc(t)}</div>
            <p>{esc(p)}</p>
          </div>
''')
A('''        </div>
        <h3 class="sub-h reveal">Governance work products the platform depends on</h3>
        <div class="pill-cloud reveal">''')
for g in gov_docs: A(f'<span>{esc(g)}</span>')
A('''</div>
      </div>
    </section>

''')
# insights photo section
A(f'''    <section class="split-section bg-alt" aria-labelledby="insight-heading">
      <div class="wrap">
        <div class="split-grid">
          <div class="split-content">
            <div class="section-label reveal">National Artisan Insights</div>
            <h2 id="insight-heading" class="section-title reveal" style="transition-delay:.08s;">Workforce insight that says what it is, and what it is not.</h2>
            <p class="reveal" style="transition-delay:.16s;">Aggregated, anonymous platform data can show where artisans work, in which trades, and how demand is moving. It is a platform estimate, not a census, so every published dataset states who is covered, how it was collected, what is missing and where it may be biased.</p>
            <p class="reveal" style="transition-delay:.22s;">Price guidance is indicative, based on enough comparable observations, and designed so that it cannot be mistaken for price control.</p>
          </div>
          <div class="split-image ds-img reveal" style="transition-delay:.08s;">
            {img('searchartisans-insights.jpg', 'Workforce analyst reviewing a regional map of trades and registrations on a monitor in an office', 800, 600)}
          </div>
        </div>
      </div>
    </section>

    <section class="split-section" aria-labelledby="community-heading">
      <div class="wrap">
        <div class="split-grid">
          <div class="split-image ds-img reveal">
            {img('searchartisans-community.jpg', 'Trade association leader addressing a small meeting of artisans in a community hall in Lagos', 800, 600)}
          </div>
          <div class="split-content">
            <div class="section-label reveal">Growth Through Community</div>
            <h2 id="community-heading" class="section-title reveal" style="transition-delay:.08s;">Every artisan can help the next one join.</h2>
            <p class="reveal" style="transition-delay:.16s;">{esc(community)}</p>
          </div>
        </div>
      </div>
    </section>

''')
# delivery stages + gates
A('''    <section class="features-section" aria-labelledby="stages-heading">
      <div class="wrap">
        <div class="section-label reveal">Our Delivery Approach</div>
        <h2 id="stages-heading" class="section-title reveal" style="transition-delay:.08s;">Proved in controlled pilots before it is scaled.</h2>
        <p class="section-lead reveal" style="transition-delay:.16s;">A platform that touches identity, money and public programmes has to earn each next step. Security, privacy, observability, tenant isolation and data governance are designed from the first stage, and any feature that depends on a partner licence, regulator approval or technical access is switched on only when that access is confirmed.</p>
        <div class="features-grid">
''')
for i, (t, p) in enumerate(stages):
    A(f'''          <article class="feature-card reveal"{delay(i % 3)}>
            <span class="stage-tag">Stage {i}</span>
            <h3>{esc(t)}</h3>
            <p>{esc(p)}</p>
          </article>
''')
A('''        </div>
        <h3 class="sub-h reveal">Twelve exit gates before a pilot is widened</h3>
        <ul class="gate-list reveal">''')
for g in gates: A(f'<li>{esc(g)}</li>')
A('''</ul>
        <div class="note-box reveal">This sequence describes how the platform is being approached. It is not a commitment that any capability is available today or by a particular date. Availability depends on pilot results and on approvals from partners and regulators.</div>
      </div>
    </section>

''')
# decisions to settle with founding client + fit + steps
A('''    <section class="audience-section" aria-labelledby="fit-heading">
      <div class="wrap">
        <div class="section-label reveal">Founding Client</div>
        <h2 id="fit-heading" class="section-title reveal" style="transition-delay:.08s;">Who we want to build the first pilot with.</h2>
        <p class="section-lead reveal" style="transition-delay:.16s;">A founding client shapes the first release and the decisions behind it. These organisations are the best fit.</p>
        <div class="audience-grid">
''')
for i, (ic, t, p) in enumerate(fit):
    A(f'''          <div class="audience-card reveal"{delay(i % 4)}>
            {icon(ic)}
            <h3>{esc(t)}</h3>
            <p>{esc(p)}</p>
          </div>
''')
A('''        </div>
        <h3 class="sub-h reveal" style="margin-top:3rem;">Decisions we settle together before build</h3>
        <div class="ctx-grid">
''')
for t, p in decisions:
    A(f'          <div class="ctx reveal"><h3>{esc(t)}</h3><p>{esc(p)}</p></div>\n')
A('''        </div>
      </div>
    </section>

''')
A('''    <section class="hiw-section" aria-labelledby="hiw-heading">
      <div class="wrap">
        <div class="section-label reveal">How an Engagement Works</div>
        <h2 id="hiw-heading" class="section-title reveal" style="transition-delay:.08s;">From first conversation to a proven pilot.</h2>
        <div class="hiw-grid">
          <div class="hiw-steps">
''')
for i, (t, p) in enumerate(steps):
    A(f'''            <div class="hiw-step reveal"{delay(i)}>
              <div class="hiw-step-num" aria-hidden="true">{i+1}</div>
              <div class="hiw-step-body">
                <h3>{esc(t)}</h3>
                <p>{esc(p)}</p>
              </div>
            </div>
''')
A(f'''          </div>
          <div class="hiw-image ds-img reveal" style="transition-delay:.12s;">
            {img('searchartisans-process.jpg', 'Plumber photographing a completed pipe repair under a kitchen sink with a phone to attach to a job record', 600, 750)}
          </div>
        </div>
      </div>
    </section>

''')
A(faq + '\n')
A(f'''    <section class="closing-cta" aria-labelledby="closing-cta-heading">
      <div class="closing-cta-bg">
        {img('searchartisans-closing.jpg', 'Group of Nigerian artisans of different trades standing together outside a workshop, tools in hand', 1920, 900)}
      </div>
      <div class="closing-cta-content">
        <div class="section-label reveal">Get Started</div>
        <h2 id="closing-cta-heading" class="reveal" style="transition-delay:.08s;">This platform is ready for a founding client.</h2>
        <p class="reveal" style="transition-delay:.16s;">The prototype is complete. If you want to shape the first pilot, bring a programme, an enterprise portfolio or a partner network to the conversation. Artisans and clients can register at searchartisan.com.</p>
        <div class="closing-cta-btns reveal" style="transition-delay:.24s;">
          <a href="/contact/" class="btn-hero-primary">Become a Founding Client</a>
          {ext_btn('btn-hero-ghost', 'Visit searchartisan.com')}
        </div>
      </div>
    </section>
  </main>

''')
newmain = ''.join(out)
m = re.search(r'<nav class="breadcrumb-bar".*?(?=  <!-- =+\s*\n\s*FOOTER)', d, re.S)
assert m
d = d[:m.start()] + newmain + d[m.end():]
OLD = "SearchArtisans is GreaterHeight's Nigerian artisan directory and business platform, connecting skilled tradespeople with clients through profiles and reviews."
NEW = "SearchArtisans is a GreaterHeight Lab prototype: a complete Nigerian artisan marketplace and business platform with safeguards, ready for a founding client."
OLD2='SearchArtisans is a GreaterHeight Lab prototype: a Nigerian artisan marketplace and business platform, complete and seeking a founding client.'
d=d.replace(OLD2,NEW)
assert OLD in d or NEW in d
d = d.replace(OLD, NEW)
assert '₦' not in re.search(r'<main.*?</main>', d, re.S).group(0), 'naira left in main'
open(PAGE, 'w', encoding='utf-8').write(d)
print('written', len(d), 'meta', len(NEW), 'shots', len(SHOTS))

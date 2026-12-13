#!/usr/bin/env python3
"""Rebuild /products/digitalsiwes/ as a premium product page.
Keeps (verbatim) the 'In short' box, the FAQ section and the FAQ JSON-LD from the existing page, and reuses the
ECertMan product-page stylesheet. Nav, footer, search, throbber and cookie popup are untouched (shared components).
Idempotent: safe to re-run."""
import re, html

PAGE = 'products/digitalsiwes/index.html'
ECERT = 'products/ecertman/index.html'
IMG = '../../assets/images/products/digitalsiwes/'

d = open(PAGE, encoding='utf-8').read()
e = open(ECERT, encoding='utf-8').read()

# ---- preserved blocks ------------------------------------------------------------------
short = re.search(r'  <section class="gh-answer-sec">.*?</section>\n', d, re.S).group(0)
faq = re.search(r'  <section class="gh-faq-sec" id="faq".*?</section>\n', d, re.S).group(0)

# ---- stylesheet: ECertMan product CSS + page extras -------------------------------------
ecss = re.search(r'<style>.*?</style>', e, re.S).group(0)
EXTRA = r"""
/* DIGITALSIWES PAGE EXTRAS */
.ds-img{background:linear-gradient(135deg,var(--forest) 0%,var(--wine) 100%);}
.hero-chips{display:flex;flex-wrap:wrap;gap:.6rem;margin-top:2.25rem;}
.hero-chip{border:1px solid rgba(151,239,201,.4);color:rgba(255,255,255,.9);font-size:.78rem;font-weight:700;padding:.45rem .9rem;border-radius:999px;background:rgba(255,255,255,.07);}
.demo-section{padding:5rem 0;background:var(--bg-alt);}
.demo-grid{display:grid;grid-template-columns:1fr 1fr;gap:2rem;margin-top:3rem;align-items:start;}
.demo-card{background:var(--white);border:1px solid var(--border);border-radius:20px;box-shadow:var(--sh-lg);overflow:hidden;}
.demo-bar{display:flex;align-items:center;gap:.5rem;padding:.85rem 1.25rem;background:var(--forest-deep);color:var(--white);font-size:.8rem;font-weight:700;}
.demo-dot{width:9px;height:9px;border-radius:50%;background:rgba(255,255,255,.35);}
.demo-dot:nth-child(2){background:rgba(151,239,201,.6);}
.demo-title{margin-left:.5rem;}
.demo-row{display:flex;justify-content:space-between;align-items:center;gap:1rem;padding:.9rem 1.25rem;border-top:1px solid var(--border);font-size:.875rem;color:var(--txt);}
.demo-row small{display:block;color:var(--txt-3);font-size:.75rem;margin-top:2px;}
.demo-row:first-of-type{border-top:0;}
.chip{flex-shrink:0;font-size:.7rem;font-weight:700;padding:.28rem .7rem;border-radius:999px;white-space:nowrap;}
.chip-draft{background:#EEEEEA;color:#55554F;}
.chip-queued{background:#FFF3D6;color:#7A5200;}
.chip-sent{background:var(--teal-pale);color:var(--teal);border:1px solid rgba(0,90,60,.18);}
.chip-ok{background:#E3F6EC;color:var(--forest);}
.chip-fix{background:var(--cr-pale);color:var(--cr);border:1px solid rgba(140,13,12,.2);}
.demo-note{padding:.9rem 1.25rem;background:var(--teal-pale);font-size:.78rem;color:var(--txt-2);line-height:1.6;border-top:1px solid var(--border);}
.bar{height:8px;background:#ECEAE4;border-radius:99px;overflow:hidden;margin-top:6px;min-width:120px;}
.bar i{display:block;height:100%;background:linear-gradient(90deg,var(--teal),var(--teal-glow));border-radius:99px;}
.bar.warn i{background:linear-gradient(90deg,var(--cr),var(--cr-mid));}
.demo-cohort{flex:1;min-width:0;}
.demo-cohort+.chip{min-width:7.5rem;text-align:center;}
.bar{min-width:0!important;}
.demo-caption{text-align:center;margin-top:1.5rem;font-size:.8rem;color:var(--txt-3);}
.state-block{margin-top:1.5rem;}
.state-label{font-size:.78rem;font-weight:700;color:var(--txt-2);margin-bottom:.5rem;}
.state-flow{display:flex;flex-wrap:wrap;gap:.4rem;align-items:center;}
.state-flow span{font-size:.78rem;font-weight:700;padding:.35rem .75rem;border-radius:999px;background:var(--teal-pale);color:var(--forest);border:1px solid rgba(0,90,60,.18);}
.state-flow span+span::before{content:'';}
.state-flow .arrow{background:none;border:0;padding:0;color:var(--cr);font-weight:700;}
.check-list{list-style:none;margin:1.25rem 0 0;padding:0;display:flex;flex-direction:column;gap:.75rem;}
.check-list li{position:relative;padding-left:1.9rem;font-size:.92rem;color:var(--txt-2);line-height:1.6;}
.check-list li::before{content:'';position:absolute;left:0;top:.35rem;width:1.05rem;height:1.05rem;border-radius:50%;background:var(--teal-pale);border:2px solid var(--teal-glow);}
.check-list li::after{content:'';position:absolute;left:.36rem;top:.55rem;width:.3rem;height:.55rem;border:solid var(--teal);border-width:0 2px 2px 0;transform:rotate(45deg);}
@media(max-width:900px){.demo-grid{grid-template-columns:1fr;}}
@media(max-width:480px){.demo-row{flex-wrap:wrap;}.hero-chip{font-size:.72rem;}}
"""
css = ecss.replace('</style>', EXTRA + '</style>')
d = re.sub(r'<style>.*?</style>', lambda m: css, d, count=1, flags=re.S)

# ---- helpers -----------------------------------------------------------------------------
def delay(i, step=.08):
    return '' if i == 0 else f' style="transition-delay:{i*step:.2f}s;"'
def svg(path, extra=''):
    return f'<svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="var(--cr)" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"{extra}>{path}</svg>'
ICON = {
 'users': '<circle cx="9" cy="8" r="3.2"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><path d="M16 5.5a3 3 0 0 1 0 5.8M18 14.4c2 .7 3.4 2.6 3.4 5.6"/>',
 'building': '<path d="M4 21V9l8-5 8 5v12"/><path d="M9 21v-6h6v6M9 11h.01M15 11h.01"/>',
 'briefcase': '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2M3 13h18"/>',
 'cap': '<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11.5V16c0 1.4 2.7 3 6 3s6-1.6 6-3v-4.5"/>',
 'search': '<circle cx="11" cy="11" r="6.5"/><path d="M20 20l-4.2-4.2"/>',
 'file': '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h4"/>',
 'book': '<path d="M5 4h11a3 3 0 0 1 3 3v13H8a3 3 0 0 1-3-3z"/><path d="M5 17a3 3 0 0 1 3-3h11M9 8h6"/>',
 'eye': '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
 'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'star': '<path d="M12 3l2.8 5.7 6.2.9-4.5 4.4 1 6.2L12 17.3 6.5 20.2l1-6.2L3 9.6l6.2-.9z"/>',
 'folder': '<path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>',
 'send': '<path d="M21 3L10 14M21 3l-7 18-4-7-7-4z"/>',
 'award': '<circle cx="12" cy="9" r="6"/><path d="M8.5 14.5L7 21l5-3 5 3-1.5-6.5"/>',
 'lock': '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
 'shield': '<path d="M12 3l8 3v6c0 5-3.4 8.2-8 9-4.6-.8-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
 'wifi': '<path d="M2 9a15 15 0 0 1 20 0M5 12.5a10.5 10.5 0 0 1 14 0M8.5 16a5.5 5.5 0 0 1 7 0"/><circle cx="12" cy="19" r="1"/>',
 'user-check': '<circle cx="9" cy="8" r="3.2"/><path d="M3 20c0-3.3 2.7-6 6-6 1.3 0 2.5.4 3.5 1.1M15 17l2 2 4-4"/>',
 'sliders': '<path d="M4 6h10M18 6h2M4 12h4M12 12h8M4 18h12M20 18h0"/><circle cx="16" cy="6" r="2"/><circle cx="10" cy="12" r="2"/><circle cx="18" cy="18" r="2"/>',
 'unlock': '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 7.5-2"/>',
 'chart': '<path d="M4 20V4M4 20h16M8 16v-5M13 16V8M18 16v-8"/>',
 'bell': '<path d="M6 9a6 6 0 0 1 12 0c0 6 2 7.5 2 7.5H4S6 15 6 9z"/><path d="M10 20a2 2 0 0 0 4 0"/>',
 'check': '<polyline points="20 6 9 17 4 12"/>',
}
def icon(name, pale=False):
    bg = ' style="background:var(--cr-pale);"' if pale else ''
    return f'<div class="audience-icon"{bg}>{svg(ICON[name])}</div>'
def ficon(name):
    return f'<div class="feature-icon">{svg(ICON[name])}</div>'
def esc(s): return html.escape(s, quote=False)

def reveal_attr(i, step=.08, cls='reveal'):
    return f'class="{cls}"{delay(i, step)}' if False else f'class="{cls}"' + delay(i, step)

# ---- content -----------------------------------------------------------------------------
audience = [
 ('building', 'Institutions and SIWES units', 'Tertiary institutions run cohorts, validate placements, assign supervisors and monitor logbook completion, visits and assessments from one coordinator workspace. Compliance records and regulatory packages are prepared from verified data instead of being retyped.', ['Cohorts', 'Master lists', 'Visits', 'Compliance']),
 ('briefcase', 'Employers and host organisations', 'Host organisations publish placements, review applications, issue offers, assign industry supervisors and approve logbook entries. A verified employer profile gives students and institutions confidence in where the training takes place.', ['Opportunities', 'Offers', 'Supervisors', 'Endorsements']),
 ('cap', 'Students and supervisors', 'Students find placements, record daily work, follow their approvals and keep their completion record. Industry and academic supervisors review entries, record visits and complete assessments without chasing paper.', ['Logbook', 'Attendance', 'Assessment', 'Certificate']),
]
principles = [
 ('eye', 'Evidence before assertion', 'Approvals, attendance and submissions carry traceable evidence. An offline entry is never shown as received or approved until the server and a supervisor have confirmed it.'),
 ('lock', 'Role-appropriate access', 'Users see only the records and actions their role allows, scoped to their institution, programme or organisation.'),
 ('wifi', 'Offline-aware by design', 'Core student workflows tolerate poor connectivity. Drafts are saved on the device and synchronised when a connection returns.'),
 ('user-check', 'Human accountability', 'The platform prepares, validates and routes. People decide. Eligibility exceptions, assessments and certificates are approved by authorised staff.'),
 ('sliders', 'Configurable rules', 'Programme, institution and regulatory requirements are settings with effective dates, not assumptions hard-coded into the software.'),
 ('unlock', 'Records never held hostage', 'A student\'s records and credentials stay accessible and verifiable, whatever the state of an institution\'s subscription.'),
]
steps = [
 ('The institution configures the programme', 'The SIWES unit sets up the session, cohorts, eligibility rules, logbook templates and required forms for each department. Students are imported or registered, checked against institutional records and confirmed as eligible.'),
 ('Students find placements and employers confirm them', 'Students search verified opportunities, apply and receive offers. The institution validates each placement against eligibility, discipline and employer checks, and the placement agreement is completed before attachment begins.'),
 ('Students record the work and supervisors review it', 'Daily and weekly entries, attendance and supporting evidence are captured on any device, including offline. The industry supervisor reviews and approves, and every approval is stored with its time and history.'),
 ('Visits, assessments and competencies are completed', 'Academic supervisors plan and record workplace visits. Assessments are scored against configured rubrics, and coordinators see late logbooks or missed visits early enough to act.'),
 ('Records are prepared for the ITF and the certificate is issued', 'The institution approves completion, regulatory records and allowance claim packages are prepared and tracked, and a completion certificate with its issuing authority and a unique QR reference is issued for anyone to verify.'),
]
caps = [
 ('search', 'Placement marketplace', 'Verified employers publish opportunities with discipline, duration, location and capacity. Students search, compare and save, and capacity is reserved while an offer is open to prevent overbooking.'),
 ('send', 'Applications, offers and agreements', 'Applications, interviews, offers and acceptance run in one tracked flow. Institutions validate each placement, and the agreement is versioned, signed and archived.'),
 ('book', 'Digital logbook', 'Structured daily and weekly entries with photographs and documents, supervisor review, correction requests and full version history. Entries can be drafted offline and queued for upload.'),
 ('eye', 'Supervision and workplace visits', 'Assign supervisors, balance workloads, schedule and record visits, and escalate welfare or training concerns. Virtual supervision is supported where a visit is not possible.'),
 ('clock', 'Attendance and timesheets', 'Daily attendance, hours and leave with supervisor approval. Location evidence is optional and explicit, and it is treated as supporting evidence, never as proof on its own.'),
 ('star', 'Assessment and competency', 'Pre-, mid- and post-placement assessments from students, employers and academic supervisors, scored against configurable rubrics with moderation and appeals.'),
 ('folder', 'Documents and forms', 'A governed repository and form builder for placement forms, reports and evidence, with versioning, approval routing and PDF output. Scanned documents are read by OCR but stay unverified until a person confirms them.'),
 ('chart', 'ITF reporting and claims', 'Master lists, placement lists and submission packages are compiled from verified records. Every claim moves through clear states: prepared, submitted, acknowledged, approved and paid.'),
 ('award', 'Certificates and verification', 'Each certificate names its issuing authority and carries a unique number and QR code. Employers and recruiters can verify it publicly, and revoked or superseded certificates are shown as such.'),
]
security = [
 ('Role-based, scoped access', 'Permissions follow the user\'s role and are limited to an organisation, programme or department. Privileged access can expire, and access can be withdrawn immediately.'),
 ('Encryption and secure storage', 'Data is encrypted in transit and at rest. Uploaded files are validated and scanned before they are stored.'),
 ('Tamper-evident audit trail', 'Sign-ins, approvals, edits, exports and administrative actions are recorded with time and actor, so any decision can be traced.'),
 ('Privacy by design', 'The platform collects only what a legitimate purpose needs and is designed with the Nigeria Data Protection Act 2023 in mind. Compliance in a given deployment depends on its configuration and on legal review.'),
 ('Integrity checks that inform people', 'Duplicate content, late entries and backdated entries are flagged for human review. A flag never sanctions anyone automatically.'),
]
who = [
 ('Students', 'Find placements, apply, record daily work, follow approvals and claim status, and download a verifiable completion certificate.', 'Search opportunities, accept offers, submit entries, view assessments'),
 ('Employers', 'Publish opportunities, review applicants, issue offers, assign supervisors, approve logbook entries and complete assessments. Endorsement letters are generated digitally.', 'Post placements, shortlist, approve logs, endorse'),
 ('Institutions', 'Monitor every placement, logbook, visit and assessment from one view, export compliance data for accreditation and prepare regulatory submissions.', 'Configure cohorts, validate placements, track compliance'),
 ('Industrial Training Fund and regulators', 'Authorised users receive structured, validated records and programme participation data, within the authority and data-sharing agreements that apply.', 'Where authorised: review submissions and track participation'),
]
outcomes = [
 ('Paperless', 'Placement, logbooks, approvals and forms live in one system, replacing paper logbooks and manual transcription.'),
 ('Traceable', 'Every entry, approval and status change has an author, a time and a history.'),
 ('Early warning', 'Coordinators see late logbooks, stalled placements and missed visits while there is still time to act.'),
 ('Verifiable', 'Certificates carry an issuer, a unique number and a QR code that employers can check without calling the institution.'),
 ('Connected', 'Students, employers, institutions and supervisors work from the same record instead of passing documents between them.'),
 ('Configurable', 'Rules, templates and workflows adapt to each institution and programme rather than forcing one process on all.'),
]

def img(file, alt, w, h, lazy=True, wrapcls=''):
    return (f'<img src="{IMG}{file}" alt="{esc(alt)}" width="{w}" height="{h}" loading="{"lazy" if lazy else "eager"}" '
            f'onerror="this.style.visibility=\'hidden\'">')

out = []
A = out.append
A('''<nav class="breadcrumb-bar" aria-label="Breadcrumb">
    <div class="breadcrumb-inner">
      <a href="/">Home</a>
      <span class="breadcrumb-sep" aria-hidden="true">›</span>
      <a href="/what-we-do/">What We Do</a>
      <span class="breadcrumb-sep" aria-hidden="true">›</span>
      <a href="/products/">Products &amp; Solutions</a>
      <span class="breadcrumb-sep" aria-hidden="true">›</span>
      <span aria-current="page">DigitalSIWES</span>
    </div>
  </nav>

  <main id="main-content">
''')
# HERO
A(f'''    <section class="product-hero" aria-labelledby="hero-heading">
      <div class="product-hero-bg">
        <img src="{IMG}digitalsiwes-hero.jpg" alt="A Nigerian trainee and supervisor reviewing a placement record" width="1920" height="1080" loading="eager" onerror="this.onerror=function(){{this.style.visibility='hidden'}};this.src='{IMG}hero-bg.jpg'">
      </div>
      <div class="product-hero-overlay"></div>
      <div class="product-hero-content">
        <div class="hero-eyebrow">Products &amp; Solutions</div>
        <h1 id="hero-heading" class="reveal">Industrial training, managed<br>from placement to certificate.</h1>
        <p class="product-hero-lead reveal" style="transition-delay:.08s;">DigitalSIWES connects students, employers, supervisors and institutions on one platform, and prepares the records the Industrial Training Fund needs. Placement, weekly logs, supervisor sign-off, reporting and certificates sit in one traceable record, and it keeps working on low-bandwidth connections.</p>
        <div class="hero-cta-row reveal" style="transition-delay:.16s;">
          <a href="/contact/" class="btn-hero-primary">Request a Demo</a>
          <a href="#platform-features" class="btn-hero-ghost">Explore Platform Features</a>
        </div>
        <div class="hero-chips reveal" style="transition-delay:.24s;">
          <span class="hero-chip">Offline-ready logbook</span>
          <span class="hero-chip">Role-based workspaces</span>
          <span class="hero-chip">Verifiable certificates</span>
          <span class="hero-chip">Built for Nigerian conditions</span>
        </div>
      </div>
    </section>

''')
A(short + '\n')
# AUDIENCE
A('''    <section class="audience-section" aria-labelledby="audience-heading">
      <div class="wrap">
        <div class="section-label reveal">Platform</div>
        <h2 id="audience-heading" class="section-title reveal" style="transition-delay:.08s;">One platform for everyone who makes industrial training work.</h2>
        <p class="section-lead reveal" style="transition-delay:.16s;">SIWES depends on several parties agreeing on one record: the student, the employer, the supervisors, the institution and the regulator. DigitalSIWES gives each a workspace built for their part of the job, on a shared and governed data foundation.</p>
        <div class="audience-grid">
''')
for i, (ic, t, p, pills) in enumerate(audience):
    A(f'''          <div class="audience-card reveal"{delay(i)}>
            {icon(ic)}
            <h3>{esc(t)}</h3>
            <p>{esc(p)}</p>
            <div class="audience-examples">{''.join(f'<span class="audience-pill">{esc(x)}</span>' for x in pills)}</div>
          </div>
''')
A('        </div>\n      </div>\n    </section>\n\n')
# PROBLEM
A(f'''    <section class="split-section bg-alt" aria-labelledby="problem-heading">
      <div class="wrap">
        <div class="split-grid">
          <div class="split-image ds-img reveal">
            {img('digitalsiwes-problem.jpg', 'SIWES coordinator at a university office desk surrounded by stacks of paper logbooks and printed placement lists', 800, 600)}
          </div>
          <div class="split-content">
            <div class="section-label reveal">The Problem</div>
            <h2 id="problem-heading" class="section-title reveal" style="transition-delay:.08s;">A national training scheme should not depend on a paper logbook.</h2>
            <p class="reveal" style="transition-delay:.16s;">Every session, large cohorts of students enter industrial attachment under a process built on paper logbooks, handwritten signatures and manual submissions. Paper logbooks can be lost, filled in after the fact or signed without being read. Coordinators cannot see who is placed, who is active and who has stalled until it is too late to help.</p>
            <p class="reveal" style="transition-delay:.22s;">The cost is not only administrative. When records cannot be trusted, the learning the scheme exists to produce is hard to demonstrate, and the credential at the end carries less weight with employers.</p>
            <p class="reveal" style="transition-delay:.28s;"><strong>DigitalSIWES replaces the paper trail with one governed record.</strong> Each entry carries its own history: who wrote it, when the server received it, who reviewed it and what they decided.</p>
          </div>
        </div>
      </div>
    </section>

''')
# PRINCIPLES
A('''    <section class="section" style="background:var(--teal-pale);padding:5rem 0;" aria-labelledby="principles-heading">
      <div class="wrap">
        <div class="section-label reveal">Design Principles</div>
        <h2 id="principles-heading" class="section-title reveal" style="transition-delay:.08s;">Six principles behind every workflow.</h2>
        <div class="audience-grid" style="margin-top:2.5rem;">
''')
for i, (ic, t, p) in enumerate(principles):
    A(f'''          <div class="audience-card reveal"{delay(i % 3)}>
            {icon(ic, pale=True)}
            <h3>{esc(t)}</h3>
            <p>{esc(p)}</p>
          </div>
''')
A('        </div>\n      </div>\n    </section>\n\n')
# HOW IT WORKS
A('''    <section class="hiw-section" id="platform-features" aria-labelledby="hiw-heading">
      <div class="wrap">
        <div class="section-label reveal">Process</div>
        <h2 id="hiw-heading" class="section-title reveal" style="transition-delay:.08s;">From eligibility to certificate in five governed steps.</h2>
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
            {img('digitalsiwes-process.jpg', 'Engineering student on a work placement writing a logbook entry on a phone beside a workshop bench', 600, 750)}
          </div>
        </div>
      </div>
    </section>

''')
# CAPABILITIES
A('''    <section class="features-section" aria-labelledby="features-heading">
      <div class="wrap">
        <div class="section-label reveal">Capabilities</div>
        <h2 id="features-heading" class="section-title reveal" style="transition-delay:.08s;">Everything a SIWES office, employer and student needs in one platform.</h2>
        <p class="section-lead reveal" style="transition-delay:.16s;">Nine integrated capabilities cover the lifecycle from placement discovery to credential verification, each with its own history and permissions.</p>
        <div class="features-grid">
''')
for i, (ic, t, p) in enumerate(caps):
    A(f'''          <article class="feature-card reveal"{delay(i % 3)}>
            {ficon(ic)}
            <h3>{esc(t)}</h3>
            <p>{esc(p)}</p>
          </article>
''')
A('        </div>\n      </div>\n    </section>\n\n')
# DEMO / UI
A('''    <section class="demo-section" aria-labelledby="demo-heading">
      <div class="wrap">
        <div class="section-label reveal">Inside the Platform</div>
        <h2 id="demo-heading" class="section-title reveal" style="transition-delay:.08s;">See where every student stands, without chasing anyone.</h2>
        <p class="section-lead reveal" style="transition-delay:.16s;">Students see the true state of each entry. Coordinators see the state of the whole cohort. Both read from the same record.</p>
        <div class="demo-grid">
          <figure class="demo-card reveal" aria-label="Illustration of a student logbook week">
            <div class="demo-bar"><span class="demo-dot"></span><span class="demo-dot"></span><span class="demo-dot"></span><span class="demo-title">Student logbook, week 6</span></div>
            <div class="demo-row"><div>Monday<small>Site inspection and fault logging</small></div><span class="chip chip-draft">Draft</span></div>
            <div class="demo-row"><div>Tuesday<small>Saved on device, waiting for a connection</small></div><span class="chip chip-queued">Queued offline</span></div>
            <div class="demo-row"><div>Wednesday<small>Received by the server</small></div><span class="chip chip-sent">Submitted</span></div>
            <div class="demo-row"><div>Thursday<small>Reviewed by the industry supervisor</small></div><span class="chip chip-ok">Approved</span></div>
            <div class="demo-row"><div>Friday<small>Supervisor asked for more detail</small></div><span class="chip chip-fix">Correction requested</span></div>
            <div class="demo-note">Each entry shows exactly where it is: on the device, received by the server, or approved by a supervisor.</div>
          </figure>
          <figure class="demo-card reveal" style="transition-delay:.08s;" aria-label="Illustration of a coordinator cohort view">
            <div class="demo-bar"><span class="demo-dot"></span><span class="demo-dot"></span><span class="demo-dot"></span><span class="demo-title">Coordinator cohort view</span></div>
            <div class="demo-row"><div class="demo-cohort">Computer Science<small>Placements confirmed</small><div class="bar"><i style="width:88%"></i></div></div><span class="chip chip-ok">On track</span></div>
            <div class="demo-row"><div class="demo-cohort">Civil Engineering<small>Logbooks on time</small><div class="bar"><i style="width:72%"></i></div></div><span class="chip chip-ok">On track</span></div>
            <div class="demo-row"><div class="demo-cohort">Accounting<small>Supervisor visits completed</small><div class="bar warn"><i style="width:34%"></i></div></div><span class="chip chip-fix">Needs attention</span></div>
            <div class="demo-row"><div class="demo-cohort">Mass Communication<small>Assessments submitted</small><div class="bar"><i style="width:61%"></i></div></div><span class="chip chip-sent">In progress</span></div>
            <div class="demo-note">Early-warning views point coordinators to the departments and students who need help first.</div>
          </figure>
        </div>
        <p class="demo-caption reveal">Illustrative interface with sample data, shown to explain how the platform presents information.</p>
      </div>
    </section>

''')
# OFFLINE
A(f'''    <section class="split-section" aria-labelledby="offline-heading">
      <div class="wrap">
        <div class="split-grid">
          <div class="split-content">
            <div class="section-label reveal">Built for Nigerian Conditions</div>
            <h2 id="offline-heading" class="section-title reveal" style="transition-delay:.08s;">Works when the network does not.</h2>
            <p class="reveal" style="transition-delay:.16s;">Students on attachment are not always near stable connectivity or power. DigitalSIWES is designed as an offline-aware web app: the logbook loads without a connection, drafts are saved on the device, and photographs and documents wait in an upload queue.</p>
            <p class="reveal" style="transition-delay:.22s;">When a connection returns, entries synchronise with a unique operation reference, so a retry never creates a duplicate. If two edits clash, the conflict is shown and resolved, not silently overwritten.</p>
            <ul class="check-list reveal" style="transition-delay:.28s;">
              <li>Drafts survive an app restart and save frequently, so a power cut costs little.</li>
              <li>Resumable uploads for photographs and supporting documents.</li>
              <li>A clear sync status on every entry, so local and confirmed states are never confused.</li>
              <li>Server time is authoritative. The device time is kept as separate evidence.</li>
            </ul>
          </div>
          <div class="split-image ds-img reveal" style="transition-delay:.08s;">
            {img('digitalsiwes-offline.jpg', 'Industry supervisor reviewing a trainee\'s logbook entry on a basic smartphone inside a small workshop', 800, 600)}
          </div>
        </div>
      </div>
    </section>

''')
# REGULATORY
A(f'''    <section class="split-section bg-alt" aria-labelledby="reg-heading">
      <div class="wrap">
        <div class="split-grid">
          <div class="split-image ds-img reveal">
            {img('digitalsiwes-institution.jpg', 'SIWES unit staff at a university reviewing a cohort placement list on a laptop and a printed master list', 800, 600)}
          </div>
          <div class="split-content">
            <div class="section-label reveal">Institutions and Regulators</div>
            <h2 id="reg-heading" class="section-title reveal" style="transition-delay:.08s;">Prepare regulatory records from verified data, and track them to the end.</h2>
            <p class="reveal" style="transition-delay:.16s;">SIWES units spend weeks compiling master lists, placement lists and reports by hand. DigitalSIWES builds them from validated student, placement and logbook records, runs checks before submission and keeps the package, its reference and its outcome together.</p>
            <p class="reveal" style="transition-delay:.22s;">The platform is deliberate about authority. It prepares, validates, routes and tracks regulatory records. Decisions to accept a submission, approve a claim or release a payment stay with the ITF and the institution, and the platform never presents one stage as another. How a package reaches the ITF (file export, an approved portal workflow or manual recording of the submission) depends on what the ITF permits.</p>
            <div class="state-block reveal" style="transition-delay:.28s;">
              <div class="state-label">Submission stages</div>
              <div class="state-flow"><span>Prepared</span><span class="arrow">›</span><span>Approved internally</span><span class="arrow">›</span><span>Submitted</span><span class="arrow">›</span><span>Acknowledged</span><span class="arrow">›</span><span>Accepted</span></div>
            </div>
            <div class="state-block reveal" style="transition-delay:.32s;">
              <div class="state-label">Allowance claim stages</div>
              <div class="state-flow"><span>Prepared</span><span class="arrow">›</span><span>Submitted</span><span class="arrow">›</span><span>Acknowledged</span><span class="arrow">›</span><span>Approved</span><span class="arrow">›</span><span>Paid</span></div>
            </div>
          </div>
        </div>
      </div>
    </section>

''')
# STATS
A('''    <section class="stats-band" aria-label="Platform scope">
      <div class="wrap">
        <div class="stats-grid">
          <div class="stat-item reveal"><div class="stat-num">4</div><div class="stat-label">Stakeholder groups working from one shared record</div></div>
          <div class="stat-item reveal" style="transition-delay:.08s;"><div class="stat-num">5</div><div class="stat-label">Allowance claim stages tracked separately, from prepared to paid</div></div>
          <div class="stat-item reveal" style="transition-delay:.16s;"><div class="stat-num">6</div><div class="stat-label">Capabilities: manage, verify, monitor, develop, connect and protect</div></div>
          <div class="stat-item reveal" style="transition-delay:.24s;"><div class="stat-num">9</div><div class="stat-label">Integrated capability areas from placement to certificate</div></div>
        </div>
      </div>
    </section>

''')
# SECURITY
A('''    <section class="security-section" aria-labelledby="security-heading">
      <div class="wrap">
        <div class="security-grid">
          <div>
            <div class="section-label reveal">Security &amp; Trust</div>
            <h2 id="security-heading" class="section-title reveal" style="transition-delay:.08s;">Security and privacy designed for student records.</h2>
            <div class="security-items">
''')
for i, (t, p) in enumerate(security):
    A(f'''              <div class="security-item reveal" style="transition-delay:{.12+i*.06:.2f}s;">
                <div class="security-check"><svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="20 6 9 17 4 12"/></svg></div>
                <div>
                  <h3>{esc(t)}</h3>
                  <p>{esc(p)}</p>
                </div>
              </div>
''')
A(f'''            </div>
          </div>
          <div class="security-image ds-img reveal" style="transition-delay:.08s;">
            {img('digitalsiwes-security.jpg', 'Platform administrator reviewing user access permissions and an audit log on a monitor in an office', 800, 600)}
          </div>
        </div>
      </div>
    </section>

''')
# WHO
A('''    <section class="who-section" aria-labelledby="who-heading">
      <div class="wrap">
        <div class="section-label reveal">Who Uses DigitalSIWES</div>
        <h2 id="who-heading" class="section-title reveal" style="transition-delay:.08s;">Built for every stakeholder in industrial training.</h2>
        <p class="section-lead reveal" style="transition-delay:.16s;">Each role gets a focused workspace and sees only what it needs, so the platform stays simple for a first-time student and complete for a SIWES director.</p>
        <div class="who-grid">
''')
for i, (t, p, ex) in enumerate(who):
    A(f'''          <div class="who-card reveal"{delay(i % 2)}>
            <h3>{esc(t)}</h3>
            <p>{esc(p)}</p>
            <div class="who-examples"><strong>Typical tasks:</strong> {esc(ex)}</div>
          </div>
''')
A('        </div>\n      </div>\n    </section>\n\n')
# OUTCOMES
A('''    <section class="outcomes-section" aria-labelledby="outcomes-heading">
      <div class="wrap">
        <div class="section-label reveal">What Changes</div>
        <h2 id="outcomes-heading" class="section-title reveal" style="transition-delay:.08s;">What changes for the people who run and take part in SIWES.</h2>
        <div class="outcomes-grid">
''')
for i, (t, p) in enumerate(outcomes):
    A(f'''          <div class="outcome-card reveal"{delay(i % 3)}>
            <div class="outcome-num" style="font-size:1.75rem;">{esc(t)}</div>
            <p>{esc(p)}</p>
          </div>
''')
A('        </div>\n      </div>\n    </section>\n\n')
A(faq + '\n')
# CLOSING CTA
A(f'''    <section class="closing-cta" aria-labelledby="closing-cta-heading">
      <div class="closing-cta-bg">
        {img('digitalsiwes-closing.jpg', 'SIWES coordinator, employer representative and student agreeing a placement around a meeting table', 1920, 900)}
      </div>
      <div class="closing-cta-content">
        <div class="section-label reveal">Get Started</div>
        <h2 id="closing-cta-heading" class="reveal" style="transition-delay:.08s;">Bring your SIWES office onto one traceable record.</h2>
        <p class="reveal" style="transition-delay:.16s;">Whether you coordinate SIWES for a university, polytechnic or college, or host students as an employer, our team will walk you through each role in the platform and discuss how it fits your process.</p>
        <div class="closing-cta-btns reveal" style="transition-delay:.24s;">
          <a href="/contact/" class="btn-hero-primary">Request a Demo</a>
          <a href="/contact/" class="btn-hero-ghost">Talk to Our Team</a>
        </div>
      </div>
    </section>
  </main>

''')
newmain = ''.join(out)
m = re.search(r'<nav class="breadcrumb-bar".*?(?=  <!-- =+\s*\n\s*FOOTER)', d, re.S)
assert m, 'footer marker not found'
d = d[:m.start()] + newmain + d[m.end():]

# ---- meta -------------------------------------------------------------------------------
OLD = "DigitalSIWES is GreaterHeight's cloud platform for Nigeria's Student Industrial Work Experience Scheme, connecting students, employers, supervisors and the ITF."
NEW = "DigitalSIWES is GreaterHeight's cloud platform for managing SIWES, from placement and digital logbooks to supervisor review, ITF records and certificates."
d = d.replace(OLD, NEW)
open(PAGE, 'w', encoding='utf-8').write(d)
print('written', len(d), 'bytes; meta desc length', len(NEW))

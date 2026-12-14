#!/usr/bin/env python3
"""Rebuild /products/searchartisans/ as a premium product page (same design family as DigitalSIWES / Academy).
Keeps 'In short' and the FAQ verbatim. Content from the SearchArtisan v1.3 audit, framed as design and delivery approach."""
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
EXTRA2 = r"""
/* SEARCHARTISANS EXTRAS */
.btn-solid{display:inline-block;background:var(--cr);color:#fff;font-weight:700;font-size:.9rem;padding:.8rem 1.5rem;border-radius:10px;text-decoration:none;}
.btn-solid:hover{background:var(--wine);}
.btn-outline{display:inline-block;border:1.5px solid var(--forest);color:var(--forest);font-weight:700;font-size:.9rem;padding:.8rem 1.5rem;border-radius:10px;text-decoration:none;}
.btn-outline:hover{background:var(--forest);color:#fff;}
.link-row{display:flex;flex-wrap:wrap;gap:.75rem;margin-top:1.5rem;}
.note-box{margin-top:2rem;padding:1.1rem 1.4rem;border-left:4px solid var(--cr);background:var(--cr-pale);border-radius:0 12px 12px 0;font-size:.9rem;line-height:1.7;color:var(--txt-2);}
.stage-tag{display:inline-block;font-size:.72rem;font-weight:700;color:var(--forest);background:var(--teal-pale);border:1px solid rgba(0,90,60,.18);border-radius:999px;padding:.25rem .7rem;margin-bottom:.9rem;}
"""
d = d.replace('</style>', EXTRA2 + '</style>', 1)

def ext_btn(cls, text, path=''):
    return f'<a class="{cls}" href="{SITE}{path}" target="_blank" rel="noopener" aria-label="{esc(text)} (opens searchartisan.com in a new tab)">{esc(text)}</a>'

audience = [
 ('tool', 'Artisans', 'Plumbers, electricians, carpenters, tailors, mechanics and builders get a professional profile with their trade, service area, portfolio and client reviews, so a reputation builds and travels beyond word of mouth.'),
 ('home', 'Homeowners and tenants', 'Find tradespeople for maintenance, renovation and repair by trade and location, and compare profiles, work samples and reviews before you call.'),
 ('briefcase', 'Developers and construction firms', 'Source specialist tradespeople for projects, with profiles and records that make it easier to shortlist and compare.'),
 ('building', 'Facility management companies', 'Build preferred supplier lists of rated artisans for multi-site maintenance, with structured work records behind each name.'),
 ('globe', 'Government and development agencies', 'Understand artisan supply, trades and regional spread through aggregated, anonymised platform insight that informs workforce and programme planning.'),
 ('wallet', 'Financial institutions', 'Use consented, verified work history as one input when designing products for self-employed tradespeople. Lending decisions stay with the lender.'),
]
caps = [
 ('search', 'Discovery and profiles', 'Search by trade, service area and availability. Profiles carry trade categories, a portfolio of work and client reviews.'),
 ('shield', 'Scoped verification', 'Phone, identity, business, association, qualification and competence checks are recorded separately, each with its source, date and limits.'),
 ('send', 'Requests, quotes and bookings', 'Clients describe the job, artisans respond with quotes, and an accepted quote becomes a booking both sides can track.'),
 ('folder', 'Work orders and evidence', 'Photographs, notes and completion confirmation are attached to the job, creating a record that supports payment, reviews and disputes.'),
 ('wallet', 'Payments and ledger', 'Platform money events are recorded in an auditable ledger. Regulated payment providers hold and settle funds, not SearchArtisans.'),
 ('star', 'Reviews, complaints and disputes', 'Reviews are tied to completed jobs. Complaints and disputes follow defined steps, with evidence rules and a route to appeal.'),
 ('sliders', 'Business tools for artisans', 'Services and pricing, customer records, scheduling, team members, expenses and equipment, kept in one workspace.'),
 ('phone', 'Assisted access', 'Mobile web that works on low-end phones and weak networks, backed by assisted channels for people who cannot rely on a smartphone.'),
 ('building', 'Enterprise and multi-site work', 'Organisations manage sites, contracts, service levels and recurring maintenance across many locations.'),
]
steps = [
 ('Discover', 'A client searches by trade and location and compares artisan profiles, work samples and reviews.'),
 ('Request and quote', 'The client describes the job. Interested artisans respond with quotes, and the client chooses.'),
 ('Book and plan', 'The accepted quote becomes a booking and a work order, with a scope both sides can see.'),
 ('Deliver and evidence', 'The artisan completes the work and records evidence. The client confirms, or raises an issue.'),
 ('Pay, review and resolve', 'Payment is recorded, the client reviews the job, and any disagreement follows a defined dispute route.'),
]
assurance = [
 ('Phone number', 'Confirmed by one-time code', 'chip-ok', 'Checked'),
 ('Identity', 'Document and source recorded', 'chip-ok', 'Checked'),
 ('Business', 'Registration evidence on file', 'chip-sent', 'In review'),
 ('Association', 'Membership not yet confirmed', 'chip-draft', 'Not checked'),
 ('Qualification', 'Issuer confirmation pending', 'chip-queued', 'Pending'),
 ('Competence', 'No assessment recorded', 'chip-draft', 'Not checked'),
]
jobstates = [
 ('Request received', 'Kitchen sink repair, Ikeja', 'chip-sent', 'Open'),
 ('Quote accepted', 'Scope and price agreed', 'chip-ok', 'Agreed'),
 ('Booked', 'Visit confirmed by both sides', 'chip-ok', 'Confirmed'),
 ('Work completed', 'Photos added by the artisan', 'chip-queued', 'Awaiting client'),
 ('Client confirmation', 'Payment recorded through the payment provider', 'chip-draft', 'Next'),
]
def lane(title, rows):
    o = f'<figure class="demo-card reveal"><div class="demo-bar"><span class="demo-dot"></span><span class="demo-dot"></span><span class="demo-dot"></span><span class="demo-title">{title}</span></div>'
    for r, sub, cls, lab in rows:
        o += f'<div class="demo-row"><div>{esc(r)}<small>{esc(sub)}</small></div><span class="chip {cls}">{lab}</span></div>'
    return o + '</figure>'
trust = [
 ('Evidence before badges', 'A single "verified" badge never stands in for every check. Each level of assurance shows who checked what, when, and what the check does not cover.'),
 ('Recovery as strong as sign-in', 'Lost phones, SIM swaps and number changes are handled through stepped-up checks, so a stolen number cannot become a stolen profile.'),
 ('Scam and arrival controls', 'Job arrival confirmation, scam reporting and complaint handling help protect clients and artisans from fake requests and fake providers.'),
 ('Safeguarding by design', 'Where minors or apprentices are involved, programmes need age rules, guardian consent, workplace suitability checks and a confidential route to raise concerns.'),
 ('Accountable staff access', 'Sensitive actions require specific permissions, are logged, and are reviewed. Access to identity and safeguarding evidence is restricted.'),
]
channels = [
 'Every consequential action taken for a user by an agent or call-centre officer needs the user\'s own confirmation.',
 'Agents show a visible identity and never collect passwords, PINs, one-time codes or payment credentials.',
 'Agent devices can be registered, time-limited and revoked remotely, and captured records are reconciled daily.',
 'Recovery routes exist for lost phones, SIM swaps and reassigned numbers, and users can dispute actions they did not authorise.',
]
fin = [
 ('A record that can support credit', 'Completed jobs, payments and reviews form a work history an artisan can choose to share with a lender. The lender makes the decision.'),
 ('Partner-led financial products', 'Insurance, equipment finance and savings are offered through regulated partners. A product is switched on only after the partner\'s authority and the platform\'s role are confirmed.'),
 ('Contributions the artisan controls', 'Any recurring contribution is a specific, informed instruction with amount, frequency and recipient shown, and it can be changed or stopped by the artisan.'),
 ('Scores are not credit decisions', 'A platform reputation score is never presented as a lender\'s credit decision.'),
]
inst = [
 ('scale', 'Government and public programmes', 'Programmes need versioned eligibility rules, conflict-of-interest checks, recorded decision reasons, an appeal route and disbursement reconciliation. Digitising a programme supports fairness, but does not guarantee it, which is why oversight stays with the sponsor.'),
 ('building', 'Enterprise maintenance', 'Asset registers, site hierarchies, planned maintenance, service-level clocks, contractor access and change approvals turn many separate jobs into one managed contract.'),
 ('cap', 'Learning and credentials', 'Apprenticeship and work-based learning need learner eligibility rules, supervisor checks, assessor independence and credential records that name the authorised issuer. SearchArtisans does not itself confer a qualification.'),
]
insight_pts = [
 'The population covered, and who is not covered',
 'How the data was collected, and the period it describes',
 'Geographic and trade coverage, and known gaps',
 'Definitions, calculation method and any suppression of small groups',
 'Known biases and limits to how representative it is',
 'Whether a figure is a platform estimate, a commissioned study or an official statistic',
]
stages = [
 ('Foundation', 'Identity, organisation and permissions models, core job states, privacy roles and security design, agreed before broad build.'),
 ('Controlled marketplace pilot', 'Onboarding, search, profiles with scoped verification, requests, quotes, bookings, evidence, reviews and support, proven in a defined area and trade mix.'),
 ('Artisan business and reliability', 'Team and scheduling tools, payout and reconciliation operations, field-agent controls and tested recovery.'),
 ('Institutional and enterprise pilots', 'Enterprise contracts, sites and assets, and selected programme pilots with decision and appeal workflows.'),
 ('Learning, credentials and registry', 'Approved training providers, safeguarding and workplace suitability controls, issuer-confirmed credentials and registry stewardship.'),
 ('Financial inclusion and advanced services', 'Regulated partner referrals, contribution mandates and open banking, only where participant status and approvals permit.'),
]
why = [
 ('Honest about limits', 'The platform states what each check covers and what it does not, and labels estimates as estimates.'),
 ('Privacy by design', 'Purpose, lawful basis and retention are decided for each use of data. Consent is used where it is the right basis, and it can be withdrawn.'),
 ('Money handled properly', 'An auditable ledger records platform money events. Regulated providers hold funds and make financial decisions.'),
 ('Built for how artisans work', 'Low-end phones, weak networks, local languages and assisted channels are design inputs, not extras.'),
 ('Accountable operations', 'Each service has an owner, a process and an escalation path, because a screen alone is not a service.'),
 ('Proved before scaled', 'Capabilities move from pilot to wider rollout only when security, support, reconciliation and recovery have been tested.'),
]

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
        <div class="hero-eyebrow">Products &amp; Solutions</div>
        <h1 id="hero-heading" class="reveal">Find, hire and grow with Nigeria's skilled tradespeople.</h1>
        <p class="product-hero-lead reveal" style="transition-delay:.08s;">SearchArtisans is a Nigerian directory and business platform that connects skilled tradespeople with homes, businesses and organisations, and is building the trusted work records that help artisans get found, win work and reach finance.</p>
        <div class="hero-cta-row reveal" style="transition-delay:.16s;">
          {ext_btn('btn-hero-primary', 'Visit searchartisan.com')}
          <a href="#platform" class="btn-hero-ghost">See How It Works</a>
        </div>
        <div class="hero-chips reveal" style="transition-delay:.24s;">
          <span class="hero-chip">Scoped verification</span>
          <span class="hero-chip">Built for low-bandwidth access</span>
          <span class="hero-chip">Privacy by design</span>
          <span class="hero-chip">Pilot-led rollout</span>
        </div>
      </div>
    </section>

''')
A(short + '\n')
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
A(f'''    <section class="split-section bg-alt" aria-labelledby="more-heading">
      <div class="wrap">
        <div class="split-grid">
          <div class="split-image ds-img reveal">
            {img('searchartisans-artisan.jpg', 'Nigerian carpenter showing a finished wardrobe to a client in a Lagos home while the client looks at photos on a phone', 800, 600)}
          </div>
          <div class="split-content">
            <div class="section-label reveal">More Than a Directory</div>
            <h2 id="more-heading" class="section-title reveal" style="transition-delay:.08s;">Skilled work is everywhere. Trusted records of it are not.</h2>
            <p class="reveal" style="transition-delay:.16s;">Most artisans in Nigeria are found by word of mouth, and their reputation stops where their network ends. Clients take a risk each time they hire, because there is no portable record of who did what, how well, and for whom.</p>
            <p class="reveal" style="transition-delay:.22s;">SearchArtisans gives each artisan a structured profile that goes beyond a name and phone number: trade category, service zone, a portfolio of work and client reviews. Artisans subscribe for ₦2,000 a year for a national client base, project leads and business support tools.</p>
            <p class="reveal" style="transition-delay:.28s;"><strong>Over time, the same records become more useful.</strong> A history of completed work can support access to credit, and aggregated, anonymous data can inform workforce planning.</p>
            <div class="link-row reveal" style="transition-delay:.32s;">{ext_btn('btn-solid', 'Visit searchartisan.com')}</div>
          </div>
        </div>
      </div>
    </section>

''')
A('''    <section class="hiw-section" id="platform" aria-labelledby="hiw-heading">
      <div class="wrap">
        <div class="section-label reveal">The Job Lifecycle</div>
        <h2 id="hiw-heading" class="section-title reveal" style="transition-delay:.08s;">One reliable loop from first search to settled job.</h2>
        <p class="section-lead reveal" style="transition-delay:.16s;">SearchArtisans is designed around a single transaction loop, with explicit rules for what happens when something goes wrong. Which parts are available at any time depends on the release stage described below.</p>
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
A('''    <section class="features-section" aria-labelledby="features-heading">
      <div class="wrap">
        <div class="section-label reveal">Capabilities</div>
        <h2 id="features-heading" class="section-title reveal" style="transition-delay:.08s;">Nine capability areas, built on shared identity, job and evidence records.</h2>
        <p class="section-lead reveal" style="transition-delay:.16s;">Each capability draws on the same trusted records instead of keeping its own copy, which keeps profiles, jobs and payments consistent. Some capabilities are live today, others are in design or pilot. See the delivery approach below for how each is introduced.</p>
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
A(f'''    <section class="demo-section" aria-labelledby="demo-heading">
      <div class="wrap">
        <div class="section-label reveal">Inside the Platform</div>
        <h2 id="demo-heading" class="section-title reveal" style="transition-delay:.08s;">Trust you can read, not a badge you have to take on faith.</h2>
        <p class="section-lead reveal" style="transition-delay:.16s;">A client sees exactly which checks an artisan has passed and which they have not. A job shows exactly where it stands.</p>
        <div class="demo-grid">
          {lane('Artisan profile: verification levels', assurance)}
          {lane('Job tracker', jobstates)}
        </div>
        <p class="demo-caption reveal">Illustrative interface with sample data, shown to explain how information is presented.</p>
      </div>
    </section>

''')
A(f'''    <section class="split-section" aria-labelledby="access-heading">
      <div class="wrap">
        <div class="split-grid">
          <div class="split-content">
            <div class="section-label reveal">Assisted Access</div>
            <h2 id="access-heading" class="section-title reveal" style="transition-delay:.08s;">Designed for people who cannot count on a smartphone.</h2>
            <p class="reveal" style="transition-delay:.16s;">A national platform cannot assume smartphone ownership, cheap data or constant connectivity. SearchArtisans is designed around a mobile web experience that works on low-end phones, supported by USSD, voice, WhatsApp, a contact centre and field agents.</p>
            <p class="reveal" style="transition-delay:.22s;">Each channel does what it does well. USSD starts registration and confirms simple actions. It is not used for rich portfolios or long forms. Assistance is useful only when it is accountable, so the design sets firm controls.</p>
            <ul class="check-list reveal" style="transition-delay:.28s;">
''')
for c in channels:
    A(f'              <li>{esc(c)}</li>\n')
A(f'''            </ul>
          </div>
          <div class="split-image ds-img reveal" style="transition-delay:.08s;">
            {img('searchartisans-channels.jpg', 'Field agent helping a tailor register on a tablet outside a market stall while the tailor reviews the details', 800, 600)}
          </div>
        </div>
      </div>
    </section>

''')
A('''    <section class="stats-band" aria-label="Platform at a glance">
      <div class="wrap">
        <div class="stats-grid">
          <div class="stat-item reveal"><div class="stat-num">₦2,000</div><div class="stat-label">Annual artisan subscription for a profile and national visibility</div></div>
          <div class="stat-item reveal" style="transition-delay:.08s;"><div class="stat-num">₦333</div><div class="stat-label">Referral reward when a referred artisan subscribes</div></div>
          <div class="stat-item reveal" style="transition-delay:.16s;"><div class="stat-num">6</div><div class="stat-label">Verification levels in the design, shown separately and never merged</div></div>
          <div class="stat-item reveal" style="transition-delay:.24s;"><div class="stat-num">6</div><div class="stat-label">Access channels in the platform design, each with defined limits</div></div>
        </div>
      </div>
    </section>

''')
A(f'''    <section class="security-section" aria-labelledby="trust-heading">
      <div class="wrap">
        <div class="security-grid">
          <div>
            <div class="section-label reveal">Trust, Safety and Safeguarding</div>
            <h2 id="trust-heading" class="section-title reveal" style="transition-delay:.08s;">Trust is built from evidence and accountability.</h2>
            <div class="security-items">
''')
for i, (t, p) in enumerate(trust):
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
            {img('searchartisans-trust.jpg', 'Support team member at a desk in a Lagos office reviewing a verification case on a monitor while on a call', 800, 600)}
          </div>
        </div>
      </div>
    </section>

''')
A(f'''    <section class="split-section bg-alt" aria-labelledby="fin-heading">
      <div class="wrap">
        <div class="split-grid">
          <div class="split-image ds-img reveal">
            {img('searchartisans-finance.jpg', 'Artisan and a financial institution officer reviewing a printed work history at a desk in a bank branch office', 800, 600)}
          </div>
          <div class="split-content">
            <div class="section-label reveal">Capital and Financial Access</div>
            <h2 id="fin-heading" class="section-title reveal" style="transition-delay:.08s;">A work history that can open doors to finance.</h2>
            <p class="reveal" style="transition-delay:.16s;">Self-employed artisans are often invisible to lenders because they have no formal record. SearchArtisans builds one, with the artisan's consent, and keeps the lines between platform and regulated provider clear.</p>
            <ul class="check-list reveal" style="transition-delay:.22s;">
''')
for t, p in fin:
    A(f'              <li><strong>{esc(t)}.</strong> {esc(p)}</li>\n')
A('''            </ul>
          </div>
        </div>
      </div>
    </section>

''')
A('''    <section class="audience-section" aria-labelledby="inst-heading">
      <div class="wrap">
        <div class="section-label reveal">Institutions and Programmes</div>
        <h2 id="inst-heading" class="section-title reveal" style="transition-delay:.08s;">Public programmes, enterprise contracts and training, with the controls each one needs.</h2>
        <p class="section-lead reveal" style="transition-delay:.16s;">Institutional work carries higher stakes than a single job. The platform treats money, identity, safety and public benefit as areas that need explicit rules.</p>
        <div class="audience-grid">
''')
for i, (ic, t, p) in enumerate(inst):
    A(f'''          <div class="audience-card reveal"{delay(i)}>
            {icon(ic)}
            <h3>{esc(t)}</h3>
            <p>{esc(p)}</p>
          </div>
''')
A('        </div>\n      </div>\n    </section>\n\n')
A(f'''    <section class="split-section" aria-labelledby="insight-heading">
      <div class="wrap">
        <div class="split-grid">
          <div class="split-content">
            <div class="section-label reveal">National Artisan Insights</div>
            <h2 id="insight-heading" class="section-title reveal" style="transition-delay:.08s;">Workforce insight that says what it is, and what it is not.</h2>
            <p class="reveal" style="transition-delay:.16s;">Aggregated, anonymous platform data can show where artisans work, in which trades, and how demand is moving. That is valuable to planners, lenders and development organisations. It is also a platform estimate, not a census, so every published dataset states its limits.</p>
            <p class="reveal" style="transition-delay:.22s;">Each dataset is accompanied by:</p>
            <ul class="check-list reveal" style="transition-delay:.28s;">
''')
for t in insight_pts:
    A(f'              <li>{esc(t)}</li>\n')
A(f'''            </ul>
          </div>
          <div class="split-image ds-img reveal" style="transition-delay:.08s;">
            {img('searchartisans-insights.jpg', 'Workforce analyst reviewing a regional map of trades and registrations on a monitor in an office', 800, 600)}
          </div>
        </div>
      </div>
    </section>

''')
A(f'''    <section class="split-section bg-alt" aria-labelledby="community-heading">
      <div class="wrap">
        <div class="split-grid">
          <div class="split-image ds-img reveal">
            {img('searchartisans-community.jpg', 'Trade association leader addressing a small meeting of artisans in a community hall in Lagos', 800, 600)}
          </div>
          <div class="split-content">
            <div class="section-label reveal">Growth Through Community</div>
            <h2 id="community-heading" class="section-title reveal" style="transition-delay:.08s;">Every artisan can help the next one join.</h2>
            <p class="reveal" style="transition-delay:.16s;">Growth on SearchArtisans is community-driven. When an artisan refers a colleague who subscribes, the referrer earns ₦333, about one sixth of the ₦2,000 annual subscription.</p>
            <p class="reveal" style="transition-delay:.22s;">Trade associations, vocational training centres and community leaders can become formal referral partners, earning commissions on the artisans they bring onto the platform.</p>
            <div class="link-row reveal" style="transition-delay:.28s;"><a class="btn-solid" href="/contact/">Become a referral partner</a></div>
          </div>
        </div>
      </div>
    </section>

''')
A('''    <section class="features-section" aria-labelledby="stages-heading">
      <div class="wrap">
        <div class="section-label reveal">Our Delivery Approach</div>
        <h2 id="stages-heading" class="section-title reveal" style="transition-delay:.08s;">Proved in controlled pilots before it is scaled.</h2>
        <p class="section-lead reveal" style="transition-delay:.16s;">A platform that touches identity, money and public programmes has to earn each next step. Capabilities move from pilot to wider rollout once security, support, reconciliation and recovery have been tested, and any feature that depends on a partner licence, regulator approval or technical access is switched on only when that access is confirmed.</p>
        <div class="features-grid">
''')
for i, (t, p) in enumerate(stages):
    A(f'''          <article class="feature-card reveal"{delay(i % 3)}>
            <span class="stage-tag">Stage {i+1}</span>
            <h3>{esc(t)}</h3>
            <p>{esc(p)}</p>
          </article>
''')
A('''        </div>
        <div class="note-box reveal">This sequence describes how the platform is being approached. It is not a commitment that any capability is available today or by a particular date. Availability depends on pilot results and on approvals from partners and regulators.</div>
      </div>
    </section>

''')
A('''    <section class="outcomes-section" aria-labelledby="why-heading">
      <div class="wrap">
        <div class="section-label reveal">Why GreaterHeight</div>
        <h2 id="why-heading" class="section-title reveal" style="transition-delay:.08s;">The principles behind the platform.</h2>
        <div class="outcomes-grid">
''')
for i, (t, p) in enumerate(why):
    A(f'''          <div class="outcome-card reveal"{delay(i % 3)}>
            <div class="outcome-num" style="font-size:1.5rem;">{esc(t)}</div>
            <p>{esc(p)}</p>
          </div>
''')
A('        </div>\n      </div>\n    </section>\n\n')
A(faq + '\n')
A(f'''    <section class="closing-cta" aria-labelledby="closing-cta-heading">
      <div class="closing-cta-bg">
        {img('searchartisans-closing.jpg', 'Group of Nigerian artisans of different trades standing together outside a workshop, tools in hand', 1920, 900)}
      </div>
      <div class="closing-cta-content">
        <div class="section-label reveal">Get Started</div>
        <h2 id="closing-cta-heading" class="reveal" style="transition-delay:.08s;">Join the SearchArtisans community.</h2>
        <p class="reveal" style="transition-delay:.16s;">Register as an artisan, post a job, or partner with the platform at searchartisan.com. Organisations that want access to artisan workforce insight, or want to integrate SearchArtisans into their services, can speak to our team.</p>
        <div class="closing-cta-btns reveal" style="transition-delay:.24s;">
          {ext_btn('btn-hero-primary', 'Visit searchartisan.com')}
          <a href="/contact/" class="btn-hero-ghost">Partner with Us</a>
        </div>
      </div>
    </section>
  </main>

''')
newmain = ''.join(out)
m = re.search(r'<nav class="breadcrumb-bar".*?(?=  <!-- =+\s*\n\s*FOOTER)', d, re.S)
assert m
d = d[:m.start()] + newmain + d[m.end():]
OLD = "SearchArtisans is a verified marketplace connecting people and businesses in Nigeria and Africa with background-checked plumbers, electricians and builders."
NEW = "SearchArtisans is GreaterHeight's Nigerian artisan directory and business platform, connecting skilled tradespeople with clients through profiles and reviews."
assert OLD in d or NEW in d
d = d.replace(OLD, NEW)
open(PAGE, 'w', encoding='utf-8').write(d)
print('written', len(d), 'meta', len(NEW))

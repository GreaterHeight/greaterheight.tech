#!/usr/bin/env python3
"""Rebuild /products/greaterheight-academy/ as a premium product page (same design family as DigitalSIWES).
Keeps 'In short' and the FAQ section verbatim. Reuses the helper/CSS head of build_digitalsiwes.py."""
import re, html
src = open('_notes/build_digitalsiwes.py', encoding='utf-8').read()
head = src[:src.index('# ---- content')]
head = head.replace("PAGE = 'products/digitalsiwes/index.html'", "PAGE = 'products/greaterheight-academy/index.html'")
head = head.replace("IMG = '../../assets/images/products/digitalsiwes/'", "IMG = '../../assets/images/products/greaterheight-academy/'")
ns = {}
exec(compile(head, 'head', 'exec'), ns)
globals().update(ns)

EXTRA2 = r"""
/* ACADEMY EXTRAS */
.card-link{display:inline-block;margin-top:1rem;font-size:.82rem;font-weight:700;color:var(--cr);text-decoration:none;border-bottom:1px solid rgba(140,13,12,.3);padding-bottom:1px;}
.card-link:hover{border-bottom-color:var(--cr);}
.link-row{display:flex;flex-wrap:wrap;gap:.75rem;margin-top:1.5rem;}
.btn-solid{display:inline-block;background:var(--cr);color:#fff;font-weight:700;font-size:.9rem;padding:.8rem 1.5rem;border-radius:10px;text-decoration:none;}
.btn-solid:hover{background:var(--wine);}
.btn-outline{display:inline-block;border:1.5px solid var(--forest);color:var(--forest);font-weight:700;font-size:.9rem;padding:.8rem 1.5rem;border-radius:10px;text-decoration:none;}
.btn-outline:hover{background:var(--forest);color:#fff;}
.exam-chips{display:flex;flex-wrap:wrap;gap:.35rem;justify-content:flex-end;}
@media(max-width:480px){.exam-chips{justify-content:flex-start;}}
"""
d = d.replace('</style>', EXTRA2 + '</style>', 1)

def img(file, alt, w, h, lazy=True, wrapcls=''):
    return (f'<img src="{IMG}{file}" alt="{esc(alt)}" width="{w}" height="{h}" loading="{"lazy" if lazy else "eager"}" '
            f'onerror="this.style.visibility=\'hidden\'">')

A_SITE = 'https://greaterheight.academy'
def ext(path, text):
    return f'<a class="card-link" href="{A_SITE}{path}" target="_blank" rel="noopener">{esc(text)}</a>'

audience = [
 ('user-check', 'Individuals', 'Career changers, graduates and working professionals build practical skills for the roles employers are hiring for. Recorded sessions and course materials let you study around a job.', '/Who-We-Serve/Individuals', 'For individuals'),
 ('briefcase', 'Businesses', 'Upskill teams on the tools they already run. Programmes are shaped around your technology stack and capability gaps, with assessment before and after training.', '/Who-We-Serve/Business', 'For businesses'),
 ('building', 'Universities', 'Bring practitioner-led, certification-aligned courses to students and staff, so graduates meet the tools used on the job before they start one.', '/Who-We-Serve/Universities', 'For universities'),
]
areas = [
 ('chart', 'Business intelligence and visualisation', 'Excel from basic to advanced, including PivotTable, PowerPivot, Power Query and DAX, plus Tableau, Power BI, SQL analytics and a Python data visualisation track.', '/Business-Analytics-and-Visualization'),
 ('book', 'Python', 'Python developer programmes, data science with Python, PySpark, statistics and machine learning engineering, with an AI certification route.', '/Mastering-Python'),
 ('shield', 'Azure cloud computing', 'Microsoft Azure training from fundamentals to administrator, developer, solutions architect, DevOps and data roles, including combined master programmes.', '/Azure-Cloud-Computing'),
 ('folder', 'SQL and SQL Server', 'SQL Server development, data analytics with SQL, data engineering, and data science with SQL Server and Azure SQL Database.', '/SQL-and-SQL-Server-Database'),
 ('sliders', 'DevOps', 'Git and GitHub, Docker, Kubernetes, Jenkins, Ansible, Puppet, Chef and Azure DevOps, taught the way delivery teams use them.', '/DevOps-Development-Program'),
 ('search', 'Data science, big data and warehousing', 'Data science training, big data engineering with PySpark, and data warehouse and ETL practice for analytics teams.', '/Data-Science'),
 ('star', 'Programming, AI and architecture', 'C#, Java, JavaScript, Rust, ASP.NET Core and .NET MAUI, alongside machine learning, generative AI and software design patterns.', ''),
 ('send', 'Digital marketing and automation', 'SEO, pay-per-click, social media, email marketing and conversion optimisation, plus robotic process automation.', ''),
]
formats = [
 ('Instructor-led classroom', 'Cohort-based training with a practitioner as lead instructor, daily labs and peer project work. Best for an immersive career change.'),
 ('Live online', 'Real-time sessions with shared lab environments, so you keep the interaction of a classroom without the travel. Recordings let you catch up.'),
 ('Recorded and self-paced', 'Recorded video lessons you can revisit on your own schedule, supported by instructor follow-up. Built for people who study around work.'),
]
leave = [
 'A portfolio of real projects built during the programme',
 'An eCertMan-verified digital certificate of completion',
 'Preparation mapped to relevant industry certifications',
 'Membership of the GreaterHeight Academy alumni network',
 'Access to career support and employer introductions',
 'Course materials you can return to after the programme',
 'A GitHub repository of your completed lab work',
 'A reference from your programme instructor on request',
]
why = [
 ('Practitioner-taught', 'Programmes are designed and taught by engineers who have delivered production systems for clients, so lessons start from real problems.'),
 ('Hands-on by default', 'Labs, projects and shared environments carry the learning. You build and deploy, not only watch.'),
 ('Certification-aligned', 'Curriculum follows the skills that recognised vendor certifications test, including the Microsoft Azure exam tracks.'),
 ('Flexible to study', 'Classroom, live online and recorded options, with schedules that suit working professionals and teams.'),
 ('Verifiable', 'Academy certificates are issued through eCertMan, so employers can check them online.'),
 ('Supported', 'Instructors follow up on questions, and admissions will help you choose the right track before you commit.'),
]
resources = [
 ('Webinars', '/Webinars', 'Live and recorded sessions on tools, careers and technology practice.'),
 ('Blog', '/Blog', 'Articles on data science, SQL, database design, open-source language models and career growth.'),
 ('Tutorials', '/Tutorials', 'Short, practical walk-throughs you can follow along with.'),
 ('White papers', '/White-Papers', 'Longer reads for teams weighing a technology or training decision.'),
 ('Podcast', '/Podcast', 'Conversations about building a career in technology.'),
 ('Events', '/Events', 'Open sessions and community events run by the Academy.'),
]
azure_roles = [
 ('Fundamentals', 'Cloud and AI basics', ['AZ-900', 'AI-900']),
 ('Administrator', 'Run and secure Azure', ['AZ-104']),
 ('Developer', 'Build apps on Azure', ['AZ-204']),
 ('Solutions architect', 'Design cloud solutions', ['AZ-305']),
 ('DevOps engineer', 'Automate delivery', ['AZ-400']),
]
azure_data = [
 ('Data fundamentals', 'Core data concepts', ['DP-900']),
 ('Data analyst', 'Model and report', ['PL-300']),
 ('Data scientist', 'Train and deploy models', ['DP-100']),
 ('Data engineer', 'Build data pipelines', ['DP-203']),
 ('Database administrator', 'Operate Azure databases', ['DP-300']),
]
def lane(title, rows):
    out = f'<figure class="demo-card reveal"><div class="demo-bar"><span class="demo-dot"></span><span class="demo-dot"></span><span class="demo-dot"></span><span class="demo-title">{title}</span></div>'
    for r, sub, codes in rows:
        chips = ''.join(f'<span class="chip chip-sent">{c}</span>' for c in codes)
        out += f'<div class="demo-row"><div>{esc(r)}<small>{esc(sub)}</small></div><div class="exam-chips">{chips}</div></div>'
    return out + '</figure>'

out = []; A = out.append
A('''<nav class="breadcrumb-bar" aria-label="Breadcrumb">
    <div class="breadcrumb-inner">
      <a href="/">Home</a>
      <span class="breadcrumb-sep" aria-hidden="true">›</span>
      <a href="/what-we-do/">What We Do</a>
      <span class="breadcrumb-sep" aria-hidden="true">›</span>
      <a href="/products/">Products &amp; Solutions</a>
      <span class="breadcrumb-sep" aria-hidden="true">›</span>
      <span aria-current="page">GreaterHeight Academy</span>
    </div>
  </nav>

  <main id="main-content">
''')
A(f'''    <section class="product-hero" aria-labelledby="hero-heading">
      <div class="product-hero-bg">
        <img src="{IMG}academy-hero.jpg" alt="Instructor and learners working through a lab exercise in a training room in Lagos" width="1920" height="1080" loading="eager" onerror="this.onerror=function(){{this.style.visibility='hidden'}};this.src='{IMG}hero-bg.jpg'">
      </div>
      <div class="product-hero-overlay"></div>
      <div class="product-hero-content">
        <div class="hero-eyebrow">Products &amp; Solutions</div>
        <h1 id="hero-heading" class="reveal">Technology training taught by the people who build it.</h1>
        <p class="product-hero-lead reveal" style="transition-delay:.08s;">GreaterHeight Academy is the training arm of GreaterHeight Technologies. Practitioner-led courses in data, Python, Azure cloud, SQL, DevOps and AI take learners from foundations to job-ready proficiency, in the classroom or online.</p>
        <div class="hero-cta-row reveal" style="transition-delay:.16s;">
          <a href="{A_SITE}" class="btn-hero-primary" target="_blank" rel="noopener">Browse Programmes</a>
          <a href="#learning-paths" class="btn-hero-ghost">Explore Learning Paths</a>
        </div>
        <div class="hero-chips reveal" style="transition-delay:.24s;">
          <span class="hero-chip">Practitioner-led</span>
          <span class="hero-chip">Classroom and online</span>
          <span class="hero-chip">Verifiable certificates</span>
          <span class="hero-chip">Microsoft Azure exam paths</span>
        </div>
      </div>
    </section>

''')
A(short + '\n')
# audience
A('''    <section class="audience-section" aria-labelledby="audience-heading">
      <div class="wrap">
        <div class="section-label reveal">Who It Is For</div>
        <h2 id="audience-heading" class="section-title reveal" style="transition-delay:.08s;">Training for people, teams and institutions that need working skills.</h2>
        <p class="section-lead reveal" style="transition-delay:.16s;">Whether you are changing careers, building a team or equipping students, the Academy designs training around what you will do with it afterwards.</p>
        <div class="audience-grid">
''')
for i, (ic, t, p, path, lab) in enumerate(audience):
    A(f'''          <div class="audience-card reveal"{delay(i)}>
            {icon(ic)}
            <h3>{esc(t)}</h3>
            <p>{esc(p)}</p>
            {ext(path, lab)}
          </div>
''')
A('        </div>\n      </div>\n    </section>\n\n')
# practitioners
A(f'''    <section class="split-section bg-alt" aria-labelledby="built-heading">
      <div class="wrap">
        <div class="split-grid">
          <div class="split-image ds-img reveal">
            {img('academy-practitioners.jpg', 'Senior engineer coaching two learners through a coding exercise at a shared desk in a Lagos training room', 800, 600)}
          </div>
          <div class="split-content">
            <div class="section-label reveal">Our Approach</div>
            <h2 id="built-heading" class="section-title reveal" style="transition-delay:.08s;">Built by practitioners, for the workforce.</h2>
            <p class="reveal" style="transition-delay:.16s;">Technical training in Africa is often too theoretical, too generic or too far from what employers need. Graduates finish a course and still cannot build a deployable system, fix a failing pipeline or design a cloud architecture under cost limits.</p>
            <p class="reveal" style="transition-delay:.22s;">The Academy takes a different route. Every programme is designed by engineers who have delivered production systems for clients in banking, healthcare, logistics, government and fintech, and who teach the way they work: with real problems, real toolchains and real standards.</p>
            <p class="reveal" style="transition-delay:.28s;"><strong>The difference shows at interview.</strong> Learners have shipped code, built infrastructure or analysed data under supervised, real-world conditions, and they can show the work.</p>
            <div class="link-row reveal" style="transition-delay:.32s;"><a class="btn-outline" href="{A_SITE}/About-Us" target="_blank" rel="noopener">About the Academy</a></div>
          </div>
        </div>
      </div>
    </section>

''')
# areas
A('''    <section class="features-section" id="learning-paths" aria-labelledby="paths-heading">
      <div class="wrap">
        <div class="section-label reveal">Learning Paths</div>
        <h2 id="paths-heading" class="section-title reveal" style="transition-delay:.08s;">Eight course areas covering the skills data, cloud and software teams use.</h2>
        <p class="section-lead reveal" style="transition-delay:.16s;">From spreadsheets to Kubernetes, the catalogue covers the skills data, cloud and software teams use every day. Each area links to its full course list on the Academy site.</p>
        <div class="features-grid">
''')
for i, (ic, t, p, path) in enumerate(areas):
    A(f'''          <article class="feature-card reveal"{delay(i % 3)}>
            {ficon(ic)}
            <h3>{esc(t)}</h3>
            <p>{esc(p)}</p>
            {ext(path, 'View courses')}
          </article>
''')
A(f'''        </div>
        <div class="link-row reveal"><a class="btn-solid" href="{A_SITE}" target="_blank" rel="noopener">See the full catalogue</a><a class="btn-outline" href="/contact/">Talk to admissions</a></div>
      </div>
    </section>

''')
# azure ladder
A(f'''    <section class="demo-section" aria-labelledby="azure-heading">
      <div class="wrap">
        <div class="section-label reveal">Certification Paths</div>
        <h2 id="azure-heading" class="section-title reveal" style="transition-delay:.08s;">A clear route through Microsoft Azure certification.</h2>
        <p class="section-lead reveal" style="transition-delay:.16s;">The Azure catalogue is organised by role, so you can start at fundamentals and move up as your responsibilities grow, or jump straight to the role you hold.</p>
        <div class="demo-grid">
          {lane('Azure role paths', azure_roles)}
          {lane('Azure data paths', azure_data)}
        </div>
        <p class="demo-caption reveal">Course mapping follows the Academy's Azure catalogue. Exam codes and availability are set by Microsoft and change over time, so confirm with admissions before you plan.</p>
        <div class="link-row reveal" style="justify-content:center;"><a class="btn-outline" href="{A_SITE}/Azure-Cloud-Computing" target="_blank" rel="noopener">View the Azure courses</a></div>
      </div>
    </section>

''')
# how it works
steps = [
 ('Talk to admissions', 'Tell the team where you are and where you want to be. They help you choose between a full path, a single course or a team programme before you commit.'),
 ('Choose your track and format', 'Pick the course area that matches the role you want, and the format that fits your life: classroom, live online or recorded and self-paced.'),
 ('Learn by building', 'Labs, projects and shared environments carry the learning. Instructors review your work and answer questions as you go.'),
 ('Certify and move forward', 'Finish with a verifiable certificate, a portfolio of your work and preparation for the relevant vendor certification, plus access to career support.'),
]
A('''    <section class="hiw-section" aria-labelledby="hiw-heading">
      <div class="wrap">
        <div class="section-label reveal">How It Works</div>
        <h2 id="hiw-heading" class="section-title reveal" style="transition-delay:.08s;">From first conversation to a certificate you can show an employer.</h2>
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
            {img('academy-process.jpg', 'Young Nigerian woman studying a recorded lesson on a laptop at a kitchen table with a notebook beside her', 600, 750)}
          </div>
        </div>
      </div>
    </section>

''')
# delivery
A(f'''    <section class="split-section" aria-labelledby="delivery-heading">
      <div class="wrap">
        <div class="split-grid">
          <div class="split-content">
            <div class="section-label reveal">How We Deliver Training</div>
            <h2 id="delivery-heading" class="section-title reveal" style="transition-delay:.08s;">Learn in the classroom, online or on your own schedule.</h2>
            <p class="reveal" style="transition-delay:.16s;">Training is offered worldwide on flexible schedules. Choose the format that matches your goals and your calendar.</p>
            <ul class="check-list reveal" style="transition-delay:.22s;">
''')
for t, p in formats:
    A(f'              <li><strong>{esc(t)}.</strong> {esc(p)}</li>\n')
A(f'''            </ul>
          </div>
          <div class="split-image ds-img reveal" style="transition-delay:.08s;">
            {img('academy-classroom.jpg', 'Small cohort of adult learners at laptops in a Lagos training room while the instructor points to a projected lab exercise', 800, 600)}
          </div>
        </div>
      </div>
    </section>

''')
# stats
A('''    <section class="stats-band" aria-label="Academy at a glance">
      <div class="wrap">
        <div class="stats-grid">
          <div class="stat-item reveal"><div class="stat-num">8</div><div class="stat-label">Course areas across data, cloud, software and marketing</div></div>
          <div class="stat-item reveal" style="transition-delay:.08s;"><div class="stat-num">3</div><div class="stat-label">Audiences served: individuals, businesses and universities</div></div>
          <div class="stat-item reveal" style="transition-delay:.16s;"><div class="stat-num">3</div><div class="stat-label">Ways to learn: classroom, live online and recorded</div></div>
          <div class="stat-item reveal" style="transition-delay:.24s;"><div class="stat-num">1</div><div class="stat-label">Certificate employers can verify online</div></div>
        </div>
      </div>
    </section>

''')
# leave with
A(f'''    <section class="security-section" aria-labelledby="leave-heading">
      <div class="wrap">
        <div class="security-grid">
          <div>
            <div class="section-label reveal">What Learners Leave With</div>
            <h2 id="leave-heading" class="section-title reveal" style="transition-delay:.08s;">Proof of skill, not only a record of attendance.</h2>
            <div class="security-items">
''')
for i, t in enumerate(leave):
    A(f'''              <div class="security-item reveal" style="transition-delay:{.1+i*.05:.2f}s;">
                <div class="security-check"><svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="20 6 9 17 4 12"/></svg></div>
                <div><p>{esc(t)}</p></div>
              </div>
''')
A(f'''            </div>
          </div>
          <div class="security-image ds-img reveal" style="transition-delay:.08s;">
            {img('academy-certificate.jpg', 'Graduate checking a digital course certificate on a laptop beside a printed portfolio of project work', 800, 600)}
          </div>
        </div>
      </div>
    </section>

''')
# corporate
A(f'''    <section class="split-section bg-alt" aria-labelledby="corp-heading">
      <div class="wrap">
        <div class="split-grid">
          <div class="split-image ds-img reveal">
            {img('academy-corporate.jpg', 'Team of company staff in a meeting room doing a hands-on training session on laptops with a trainer at the whiteboard', 800, 600)}
          </div>
          <div class="split-content">
            <div class="section-label reveal">Corporate and University Training</div>
            <h2 id="corp-heading" class="section-title reveal" style="transition-delay:.08s;">Programmes designed around your stack and your gaps.</h2>
            <p class="reveal" style="transition-delay:.16s;">Off-the-shelf courses rarely match what a team actually runs. For organisations, the Academy builds programmes around your technology stack, your capability gaps and your strategic objectives, delivered at your premises, at a training facility or online.</p>
            <p class="reveal" style="transition-delay:.22s;">Assessments before and after training show what changed, so you can judge the return on the time your people spend. Universities can partner with the Academy to give students practitioner-led, certification-aligned courses alongside their degree.</p>
            <div class="link-row reveal" style="transition-delay:.28s;"><a class="btn-solid" href="{A_SITE}/Who-We-Serve/Business" target="_blank" rel="noopener">Corporate training</a><a class="btn-outline" href="{A_SITE}/Who-We-Serve/Universities" target="_blank" rel="noopener">University partnerships</a></div>
          </div>
        </div>
      </div>
    </section>

''')
# why
A('''    <section class="outcomes-section" aria-labelledby="why-heading">
      <div class="wrap">
        <div class="section-label reveal">Why GreaterHeight Academy</div>
        <h2 id="why-heading" class="section-title reveal" style="transition-delay:.08s;">What sets the training apart.</h2>
        <div class="outcomes-grid">
''')
for i, (t, p) in enumerate(why):
    A(f'''          <div class="outcome-card reveal"{delay(i % 3)}>
            <div class="outcome-num" style="font-size:1.5rem;">{esc(t)}</div>
            <p>{esc(p)}</p>
          </div>
''')
A('        </div>\n      </div>\n    </section>\n\n')
# resources
A('''    <section class="audience-section" aria-labelledby="res-heading">
      <div class="wrap">
        <div class="section-label reveal">Keep Learning</div>
        <h2 id="res-heading" class="section-title reveal" style="transition-delay:.08s;">Free resources from the Academy.</h2>
        <p class="section-lead reveal" style="transition-delay:.16s;">Not ready to enrol? Start with what the Academy publishes for the technology community.</p>
        <div class="audience-grid">
''')
for i, (t, path, p) in enumerate(resources):
    A(f'''          <div class="audience-card reveal"{delay(i % 3)}>
            <h3>{esc(t)}</h3>
            <p>{esc(p)}</p>
            {ext(path, 'Open ' + t.lower())}
          </div>
''')
A('        </div>\n      </div>\n    </section>\n\n')
A(faq + '\n')
A(f'''    <section class="closing-cta" aria-labelledby="closing-cta-heading">
      <div class="closing-cta-bg">
        {img('academy-closing.jpg', 'Group of learners and an instructor talking together after a session in a bright Lagos training room', 1920, 900)}
      </div>
      <div class="closing-cta-content">
        <div class="section-label reveal">Get Started</div>
        <h2 id="closing-cta-heading" class="reveal" style="transition-delay:.08s;">Start your technology learning journey.</h2>
        <p class="reveal" style="transition-delay:.16s;">Whether you are making a career change, adding practical skills after graduation or upskilling a team, there is a programme designed for your situation. Speak to the admissions team to find the right fit.</p>
        <div class="closing-cta-btns reveal" style="transition-delay:.24s;">
          <a href="{A_SITE}/Get-Advice" class="btn-hero-primary" target="_blank" rel="noopener">Get Advice</a>
          <a href="/contact/" class="btn-hero-ghost">Talk to Our Team</a>
        </div>
      </div>
    </section>
  </main>

''')
newmain = ''.join(out)
m = re.search(r'<nav class="breadcrumb-bar".*?(?=  <!-- =+\s*\n\s*FOOTER)', d, re.S)
assert m
d = d[:m.start()] + newmain + d[m.end():]
OLD = "GreaterHeight Academy is the training arm of GreaterHeight Technologies: programmes in software development, cloud, data engineering, cybersecurity and AI."
NEW = "GreaterHeight Academy is GreaterHeight Technologies' training arm: practitioner-led courses in data, Python, Azure cloud, SQL, DevOps and AI, online or live."
OLD2 = 'GreaterHeight Academy is the training arm of GreaterHeight Technologies: practitioner-led courses in data, Python, Azure cloud, SQL, DevOps and AI.'
d = d.replace(OLD2, NEW)
assert OLD in d or NEW in d
d = d.replace(OLD, NEW)
open(PAGE, 'w', encoding='utf-8').write(d)
print('written', len(d), 'meta', len(NEW))

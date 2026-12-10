import sys
B='/home/claude/greaterheight.tech/what-we-do/digital-pr-communication/blog/'
E={}
def add(f,old,new,n=1): E.setdefault(f,[]).append((old,new,n))
A='crisis-reputation-72-hour/index.html'; C='crisis-reputation-first-24-hours/index.html'

def src(items):
    lis='\n'.join(f'  <li><a href="{u}" target="_blank" rel="noopener noreferrer">{t}</a></li>' for t,u in items)
    return f'<div class="sources-block">\n  <h2>Sources &amp; Further Reading</h2>\n  <ul>\n{lis}\n  </ul>\n</div>\n'

NDPC=("Nigeria Data Protection Commission, General Application and Implementation Directive (GAID) 2025","https://ndpc.gov.ng/wp-content/uploads/2025/07/NDP-ACT-GAID-2025-MARCH-20TH.pdf")
PWC=("PwC Nigeria, An Overview of the Nigeria Data Protection Act 2023","https://pwc.com/ng/en/assets/pdf/regulatory-alert-august-2023.pdf")
CDC1=("US CDC, Risk Communication: be first, be right, be credible","https://www.cdc.gov/healthcommunication/risk_communication.html")
CDC2=("US CDC, Crisis and Emergency Risk Communication: Introduction (2018 update)","https://stacks.cdc.gov/view/cdc/120677/cdc_120677_DS1.pdf")
RECRAWL=("Google Search Central, Ask Google to recrawl your URLs","https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl")
ALERTS=("Google Search Help, Create an alert","https://support.google.com/websearch/answer/4815696")
REMOVE=("Google Search Help, Remove web results from Google Search","https://support.google.com/websearch/answer/11080680")
PERSONAL=("Google Search Help, Find and remove personal info in Google Search results","https://support.google.com/websearch/answer/12719076")
WA=("WhatsApp Help Center, How to use broadcast lists","https://whatsapp.com/faq/iphone/23782313")

METH_OLD="""  <p>This article draws on GreaterHeight Technologies' direct experience advising Nigerian founders, executives, and businesses on <a href="/what-we-do/digital-pr-communication/">digital PR</a> strategy. Where the article references platform behaviour, search patterns, or industry practice, those references reflect current conditions as of the date shown above. Platform policies, algorithm changes, and regulatory environments evolve: readers should verify time-sensitive details before making decisions. This article does not constitute legal, financial, or professional advice.</p>"""
METH_A="""  <p>This article draws on GreaterHeight Technologies' experience advising Nigerian founders, executives, and businesses on <a href="/what-we-do/digital-pr-communication/">digital PR</a> and reputation. The 72-hour structure, the timings and the severity thresholds in the tables are our own practical framework, offered as a planning aid and not as research findings or industry benchmarks, so adapt them to the facts of each situation. Statements about data breach notification come from the Nigeria Data Protection Act 2023 and the Nigeria Data Protection Commission's 2025 directive. The advice to say what is known, what is not yet known and when you will update follows the principles in US CDC crisis communication guidance. Statements about Google features come from Google's own help pages. All sources are listed above. Rules and platform features change, so check time-sensitive details before you act. This article is not legal advice: if your incident involves personal data, regulators or possible legal claims, speak to a qualified lawyer.</p>"""
METH_C="""  <p>This article draws on GreaterHeight Technologies' experience advising Nigerian founders, executives, and businesses on <a href="/what-we-do/digital-pr-communication/">digital PR</a> and reputation. The hour-by-hour timings and the severity levels in the tables are our own practical framework, offered as a planning aid and not as research findings or industry benchmarks, so adapt them to the facts of each situation. Statements about data breach notification come from the Nigeria Data Protection Act 2023 and the Nigeria Data Protection Commission's 2025 directive. The advice to say what is known, what is not yet known and when you will update follows the principles in US CDC crisis communication guidance. Statements about Google and WhatsApp features come from their own help pages. All sources are listed above. Rules and platform features change, so check time-sensitive details before you act. This article is not legal advice: if your incident involves personal data, regulators or possible legal claims, speak to a qualified lawyer.</p>"""

# ---------- 72-HOUR
add(A,"<li>Hours 24-72 are when most brands either recover control of the narrative or cede it permanently to others.</li>","<li>Hours 24-72 are often when a brand either recovers control of the narrative or loses it to others.</li>")
add(A,"Seventy-two hours is roughly how long a reputational crisis has to establish its dominant narrative before that narrative begins to calcify. Within three days, most observers who are going to form an opinion have done so.","Seventy-two hours is a useful planning window, not a fixed deadline. In many crises the dominant narrative begins to take shape within the first few days, and many observers form an early opinion in that time.")
add(A,"but the foundation of how the crisis resolves is typically set within that window.","but the foundation of how the crisis resolves is often set within that window.")
add(A,"Hours 24 to 72 are when narrative control either solidifies or slips away permanently.","Hours 24 to 72 are often when narrative control is either consolidated or lost.")
add(A,"The first 48 hours are when the most consequential intervention is possible.","The first 48 hours are when intervention is usually easiest.")
add(A,"After 72 hours, most of the initial damage has been indexed and the window for first-impression management has closed.","After the first few days, crisis content is likely to be indexed, and shaping what people find becomes slower, sustained work. Google says indexing can take anywhere from a few days to a few weeks, so timing varies from page to page.")
add(A,'<div class="stat-tile"><span class="stat-tile-value">48 hrs</span><span class="stat-tile-label">The window in which most crisis narratives are fixed by public perception</span></div>\n  <div class="stat-tile"><span class="stat-tile-value">3x</span><span class="stat-tile-label">Amplification multiplier of crisis content on social media compared to response content</span></div>\n  <div class="stat-tile"><span class="stat-tile-value">72 hrs</span><span class="stat-tile-label">Time within which most reputational crises either stabilise or escalate beyond control</span></div>',
    '<div class="stat-tile"><span class="stat-tile-value">72 hrs</span><span class="stat-tile-label">Deadline to notify the Nigeria Data Protection Commission of a personal data breach that risks people\'s rights (NDPA 2023, section 40)</span></div>\n  <div class="stat-tile"><span class="stat-tile-value">Immediately</span><span class="stat-tile-label">When affected individuals must be told if the breach is likely to be high risk to them</span></div>\n  <div class="stat-tile"><span class="stat-tile-value">3 phases</span><span class="stat-tile-label">Contain and acknowledge (0-24 hrs), demonstrate and document (24-48 hrs), suppress and recover (48-72 hrs)</span></div>')
add(A,"Companies that issue a measured, evidence-backed statement by the end of Hour 36 consistently report better long-term reputational outcomes than those who continue to delay. The delay is rarely strategic;","Aim to issue a measured, evidence-backed statement by the end of Hour 36. Delay at this stage is rarely strategic;")
add(A,"Many organisations that experience a reputational crisis and manage it well emerge with stronger internal processes and stakeholder relationships than before the crisis occurred.","Organisations that manage a crisis well can emerge with stronger internal processes and stakeholder relationships than before.")
add(A,"Address those first.</p>\n","Address those first.</p>\n<div class=\"box note\"><span class=\"box-label\">If Personal Data Is Involved</span><p>Under the Nigeria Data Protection Act 2023, a data controller must notify the Nigeria Data Protection Commission within 72 hours of becoming aware of a personal data breach that is likely to risk people's rights and freedoms, and must tell affected individuals immediately where the risk to them is high. Treat that clock as running alongside your communications plan, and take legal advice on whether it applies to your incident.</p></div>\n")
add(A,'<div class="methodology-note">',src([NDPC,PWC,CDC1,CDC2,RECRAWL,ALERTS,REMOVE])+'<div class="methodology-note">')
add(A,METH_OLD,METH_A)
add(A,'"dateModified": "2026-11-12"','"dateModified": "2026-12-10"')

# ---------- FIRST 24 HOURS
add(C,"<figcaption>The first two hours are the highest-leverage window in any reputation crisis.</figcaption>","<figcaption>The first hours of a crisis are often the highest-leverage window for shaping the response.</figcaption>")
add(C,"The first 24 hours are the highest-leverage window in any reputation crisis:","The first 24 hours are often the highest-leverage window in a reputation crisis:")
add(C,"<li>Silence is interpreted as admission or incompetence; a brief holding statement must be issued within two hours.</li>","<li>Silence is often read as admission or evasion; aim to issue a brief holding statement within the first few hours, sooner for severe crises.</li>")
add(C,"<li>Nigerian social media crises spread primarily via WhatsApp and Twitter/X and require platform-specific responses.</li>","<li>Nigerian social media crises often move across WhatsApp and Twitter/X, so responses should be platform-specific.</li>")
add(C,"<li>Most crises are recoverable if the response is honest, timely, and shows genuine accountability.</li>","<li>Many crises are recoverable if the response is honest, timely, and shows genuine accountability.</li>")
add(C,"A good holding statement takes 20 to 40 minutes to draft and approve; the pressure to publish sooner than that often produces statements that make the situation worse.","A good holding statement can be drafted quickly, but pressure to publish before the facts are confirmed often produces statements that make the situation worse.")
add(C,"It is based on how reputation damage actually accumulates: fastest in the first 1 to 6 hours, tapering as the narrative stabilises or as a competing story displaces yours in the news cycle.","It reflects our experience of how reputational damage tends to build: quickly in the first hours, then tapering as the narrative settles or a competing story displaces yours in the news cycle.")
add(C,'<span class="stat-tile-label">Maximum response window before silence is interpreted as confirmation of a crisis claim</span>','<span class="stat-tile-label">A reasonable target for a first holding statement in a fast-moving public crisis</span>')
add(C,'<div class="stat-tile"><span class="stat-tile-value">72%</span><span class="stat-tile-label">Reputational damage attributable to slow or no response rather than the original incident</span></div>','<div class="stat-tile"><span class="stat-tile-value">256</span><span class="stat-tile-label">Contacts per WhatsApp broadcast list; only people who have saved your number receive the message</span></div>')
add(C,"This is a slow process, typically taking 6 to 18 months to show meaningful improvement, and it requires","This is a slow process that usually takes months rather than weeks, and it requires")
add(C,"Send a direct message to your client broadcast list via WhatsApp for Business confirming the situation and your response","Message key clients directly, or through a broadcast list (only contacts who have saved your number receive broadcast messages), confirming the situation and your response")
add(C,"the coverage will remain indexed and searchable for years.","the coverage is likely to stay indexed and searchable for a long time.")
add(C,"that content will likely remain indexed indefinitely.","that content is likely to remain searchable for a long time.")
add(C,"Are there legal or regulatory obligations to disclose that have a time limit? Address these first,","Are there legal or regulatory obligations to disclose that have a time limit? (For example, a personal data breach that risks people's rights must be reported to the Nigeria Data Protection Commission within 72 hours of becoming aware.) Address these first,")
add(C,"do not remove results simply because a company finds them damaging.","do not remove results simply because a company finds them damaging. Google does provide removal routes for defined categories, such as certain personal information and content that is unlawful, but these do not cover coverage that is merely unflattering.",2)
add(C,'<div class="methodology-note">',src([NDPC,CDC1,CDC2,WA,RECRAWL,ALERTS,REMOVE,PERSONAL])+'<div class="methodology-note">')
add(C,METH_OLD,METH_C)
add(C,'"dateModified": "2026-11-22"','"dateModified": "2026-12-10"')

bad=0; out={}
for f,L in E.items():
    s=open(B+f,encoding='utf-8').read()
    for old,new,n in L:
        c=s.count(old)
        if c!=n: print('COUNT',f[:24],c,'exp',n,'::',old[:90].replace('\n','\\n')); bad+=1; continue
        s=s.replace(old,new)
    out[f]=s
print('problems',bad)
if '--apply' in sys.argv and not bad:
    for f,s in out.items(): open(B+f,'w',encoding='utf-8').write(s)
    print('written')

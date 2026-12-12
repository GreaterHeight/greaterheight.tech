#!/usr/bin/env python3
"""12 Dec 2026 (approved): remove em dashes from visible copy on Our Approach and How We Do It, and from the mega-menu
and logo label shared by every page. Idempotent; every replacement is an exact snippet."""
import glob, os, re
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
A = [  # Our Approach
 ('better after we leave than it was before we arrived — and that requires', 'better after we leave than it was before we arrived, and that requires'),
 ('Scope based on what they actually need — and say when those differ', 'Scope based on what they actually need, and say when those differ'),
 ('Every GreaterHeight engagement — regardless of size or service area — moves', 'Every GreaterHeight engagement, regardless of size or service area, moves'),
 ('we say so here — not after we have taken a deposit', 'we say so here, not after we have taken a deposit'),
 ('detailed scope of work — what we will build', 'detailed scope of work: what we will build'),
 ('architecture decision record — the rationale', 'architecture decision record: the rationale'),
 ('or a hybrid — determined during Scoping', 'or a hybrid, determined during Scoping'),
 ('as soon as it is confirmed — not at the end of a sprint', 'as soon as it is confirmed, not at the end of a sprint'),
 ('Deployment is not the end of an engagement — it is the point', 'Deployment is not the end of an engagement; it is the point'),
 ("to the client's team — or to whoever will maintain", "to the client's team, or to whoever will maintain"),
 ('we name it — even if it makes', 'we name it, even if it makes'),
 ('African operating context — where infrastructure', 'African operating context, where infrastructure'),
 ("the client's team — or a competent successor team — understand", "the client's team, or a competent successor team, understand"),
 ('a scoping failure — ambiguity in the original', 'a scoping failure: ambiguity in the original'),
 ('make ourselves indispensable — it is to build', 'make ourselves indispensable; it is to build'),
 ('is documented — with the decision itself', 'is documented, with the decision itself'),
 ('deployment runbooks — everything a developer', 'deployment runbooks: everything a developer'),
 ('troubleshooting steps — available for the', 'troubleshooting steps, available for the'),
 ('end users — covering day-to-day operation', 'end users, covering day-to-day operation'),
 ('on-call procedures — so the client knows', 'on-call procedures, so the client knows'),
 ('assigned to the client — not held in our name', 'assigned to the client, not held in our name'),
]
H = [  # How We Do It
 ('sequence of phases — with clear accountability', 'sequence of phases, with clear accountability'),
 ('assigned per project — not rotated across dozens', 'assigned per project, not rotated across dozens'),
 ('direct access to your team — never filtered', 'direct access to your team, never filtered'),
 ('and timeline — the rigour at each gate does not', 'and timeline; the rigour at each gate does not'),
 ('security framework — reviewed by a senior architect', 'security framework, reviewed by a senior architect'),
 ('Agile — With the Discipline of a Structured Practice', 'Agile, With the Discipline of a Structured Practice'),
 ('we take what works — short iterations, continuous delivery, adaptive planning — and pair it', 'we take what works (short iterations, continuous delivery, adaptive planning) and pair it'),
 ('Quality is not a final check — it is enforced', 'Quality is not a final check; it is enforced'),
 ('they have to decode — in a format', 'they have to decode, but in a format'),
 ('coming week — delivered every Friday', 'coming week, delivered every Friday'),
 ('project sponsor — not a status read-out, a working conversation', 'project sponsor, not a status read-out but a working conversation'),
 ('ad-hoc questions — with agreed response', 'ad-hoc questions, with agreed response'),
 ('for the engagement — not pulled from a shared pool', 'for the engagement, not pulled from a shared pool'),
 ('data engineers — matched to the specific stack', 'data engineers, matched to the specific stack'),
 ("project's requirements — not vendor relationships", "project's requirements, not vendor relationships"),
 ('actually operate — not to fit a billing template', 'actually operate, not to fit a billing template'),
 ('A full engineering pod — PM, architect, engineers, QA — assigned', 'A full engineering pod (PM, architect, engineers, QA) assigned'),
 ('into your team — working within your processes', 'into your team, working within your processes'),
]
def apply(path, reps):
    s = open(path, encoding='utf-8').read(); n = 0
    for o, nw in reps:
        if o in s:
            assert s.count(o) >= 1; s = s.replace(o, nw); n += 1
    open(path, 'w', encoding='utf-8').write(s); return n
print('approach', apply('who-we-are/our-approach/index.html', A), 'of', len(A))
print('how', apply('how-we-do-it/index.html', H), 'of', len(H))
# shared: mega-menu footer line and logo aria-label, every page
MEGA = [('de-risks any build &#8212; proof before estimate.', 'de-risks any build: proof before estimate.'),
        ('de-risks any build — proof before estimate.', 'de-risks any build: proof before estimate.'),
        ('aria-label="GreaterHeight Technologies — home"', 'aria-label="GreaterHeight Technologies, home"')]
c = 0
for f in glob.glob('**/*.html', recursive=True):
    if f.startswith(('_notes', 'tools')): continue
    s = open(f, encoding='utf-8').read(); o = s
    for a, b in MEGA: s = s.replace(a, b)
    if s != o: open(f, 'w', encoding='utf-8').write(s); c += 1
print('shared nav files changed', c)

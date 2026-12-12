#!/usr/bin/env python3
"""12 Dec 2026 (approved): reword or correct unsourced statistics and superlatives found by the claims scan.
Idempotent: every edit is an exact snippet; counts are asserted. Sources checked on 12 Dec 2026:
NIBSS 2023 instant payments N600.36 trillion, up 55% on N387 trillion in 2022; EFInA A2F 2023: 28.8 million adults
(26%) financially excluded; 200+ fintechs and 17 licensed mobile money operators (2024 press reports of NIBSS data)."""
import os, glob
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def edit(path, reps):
    s = open(path, encoding='utf-8').read(); ch = 0
    for old, new, n in reps:
        c = s.count(old)
        if c == 0 and new in s: continue
        assert c == n, (path, old[:60], c); s = s.replace(old, new); ch += 1
    open(path, 'w', encoding='utf-8').write(s); return ch
R = {
'index.html': [
 ('Every GreaterHeight engineer uses AI pair programming, automated test generation, and code-review copilots — shipping 40% faster than traditional teams.',
  'Our engineers use AI pair programming, automated test generation and code-review assistants to speed up delivery without lowering quality.', 1),
 ('Cloud-native architecture, CI/CD pipelines, infrastructure as code, and 24/7 monitoring for zero-downtime operations.',
  'Cloud-native architecture, CI/CD pipelines, infrastructure as code and monitoring designed to keep your operations running.', 1),
 ('Our engineers are certified and experienced across all major cloud providers, languages, frameworks, and data platforms.',
  'Our engineers work across the major cloud providers, languages, frameworks and data platforms.', 1),
 ('moving from first prototype to deployed system in days, not quarters.', 'moving from first prototype to a deployed system.', 1),
],
'about/index.html': [('<h2>Rooted in Nigeria.<br>Trusted Globally.</h2>', '<h2>Rooted in Nigeria.<br>Working Internationally.</h2>', 1)],
'who-we-are/company-overview/index.html': [
 ('Built in Lagos. Trusted Globally.', 'Built in Lagos. Working Internationally.', 2),
 ('<strong>Trusted Globally.</strong>', '<strong>Working Internationally.</strong>', 1)],
'why-nigeria/index.html': [('<h3>Built Here, Trusted Globally</h3>', '<h3>Built Here, Working Internationally</h3>', 1)],
'case-studies/ecertman-by-greaterheight/index.html': [('has a clear, guaranteed turnaround window', 'has a clear turnaround window', 1)],
'case-studies/fintech-platform/index.html': [
 ('<div class="stat-num">133M</div><div class="stat-lbl">financially excluded Nigerians, the largest unbanked population in Africa (EFInA 2023)</div>',
  '<div class="stat-num">28.8M</div><div class="stat-lbl">adult Nigerians financially excluded, 26% of adults (EFInA Access to Financial Services survey, 2023)</div>', 1),
 ('<div class="stat-num">&#8358;142T</div><div class="stat-lbl">total value of NIP transactions processed through NIBSS in 2023, up 55% year-on-year</div>',
  '<div class="stat-num">&#8358;600T</div><div class="stat-lbl">total value of instant payments (NIP) processed through NIBSS in 2023, up 55% on 2022 (NIBSS)</div>', 1),
 ('<div class="stat-num">3,200+</div><div class="stat-lbl">licensed fintechs operating in Nigeria as of 2024, with new CBN licensing pathways open</div>',
  '<div class="stat-num">200+</div><div class="stat-lbl">fintech companies operating in Nigeria, of which 17 are licensed mobile money operators (2024 industry reports)</div>', 1),
],
'what-we-do/data/cloud-migration/index.html': [('zero-downtime cutover strategies', 'cutover strategies built to minimise downtime', 0)],
'what-we-do/engineering/web-application/index.html': [
 ('Zero-downtime deployments and instant rollback capability on all production environments.', 'Automated deployments with rollback capability, designed to avoid downtime.', 1)],
'what-we-do/index.html': [('with guaranteed SLAs.', 'with agreed SLAs.', 1)],
'who-we-are/index.html': [('<p>Certified project and product managers who', '<p>Experienced project and product managers who', 1)],
'products/searchartisans/index.html': [('&#8358;333 — 16.667% of the annual &#8358;2,000 subscription fee', '&#8358;333, about one sixth of the annual &#8358;2,000 subscription fee', 1)],
}
for p, reps in R.items():
    if p == 'what-we-do/data/cloud-migration/index.html':
        s = open(p, encoding='utf-8').read(); k = s.count('zero-downtime cutover strategies')
        reps = [(a, b, k) for a, b, _ in reps]
    print(p, edit(p, reps))

#!/usr/bin/env python3
"""11 Dec 2026 (approved): align Home, FAQ and Analytics & BI with the reworded trust claims. Idempotent."""
import os, re
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def edit(path, reps, rxs=()):
    s = open(path, encoding='utf-8').read()
    for old, new, n in reps:
        if new in s and old not in s: continue
        assert s.count(old) == n, (path, old[:60], s.count(old)); s = s.replace(old, new)
    for pat, new in rxs:
        if not re.search(pat, s, re.S): continue
        s = re.sub(pat, new, s, count=1, flags=re.S)
    open(path, 'w', encoding='utf-8').write(s)

Q = 'What happens if an engineer is not the right fit?'
HOME_ONBOARD_OLD = 'We can provide shortlisted profiles within 48 hours and have engineers onboarded within 1–2 weeks for most roles. Our bench of pre-vetted engineers means you are not starting from scratch every time.'
HOME_ONBOARD_NEW = 'Our bench of pre-vetted engineers means you are not starting from scratch every time, so we can share shortlisted profiles quickly. Onboarding time depends on the role and your requirements, and we agree it with you up front.'
edit('index.html', [
 (HOME_ONBOARD_OLD, HOME_ONBOARD_NEW, 2),
 ('What is the 10-Day Replacement Guarantee?', Q, 2),
 ('If an engineer does not meet your expectations within the first 10 days, we replace them at no extra charge. No difficult conversations, no downtime.', 'If an engineer is not the right fit, we arrange a replacement, on the terms agreed in your contract. Tell us early so we can act quickly.', 2),
 ('<span>94% On-Time Delivery</span>', '<span>Agreed Delivery Dates</span>', 2),
 ('<span>35+ Projects Delivered</span>', '<span>Production-First Delivery</span>', 2),
 ('<span>10-Day Replacement Guarantee</span>', '<span>Replacement if the Fit Is Wrong</span>', 2),
 ('<span>Profiles in 48 Hours</span>', '<span>Profiles Shared Quickly</span>', 2),
 ('<span class="hl">On time, every time.</span>', '<span class="hl">Delivered to agreed dates.</span>', 1),
 ('Our 94% on-time delivery rate is not a marketing figure — it is a contractual commitment backed by SLA guarantees and our 10-Day Replacement Guarantee.', 'Delivery dates are agreed in each statement of work, and if an engineer is not the right fit, we arrange a replacement on the terms in your contract.', 1),
], [(r'\n\s*<div class="trust-stats">.*?</div>\s*</div>(?=\s*<div class="social-actions">)', '')])

edit('insights/faq/index.html', [
 ('What is the 10-Day Replacement Guarantee?', Q, 2),
 ('If an engineer placed with your team does not meet your expectations within the first 10 working days, we replace them at no extra cost. No awkward conversations, no penalties, no delays. We stand behind every engineer we place.', 'If an engineer placed with your team is not the right fit, we arrange a replacement, on the terms agreed in your contract. Tell us early so we can act quickly.', 2),
 ('We can present shortlisted profiles within 48 hours and have engineers onboarded and working within 1–2 weeks for most roles.', 'We can present shortlisted profiles quickly. Onboarding time depends on the role and your requirements, and we agree it with you up front.', 2),
 ('You receive profiles within 48 hours and can interview before onboarding begins.', 'You receive profiles quickly and can interview before onboarding begins.', 1),
 ('Covered by our 10-day replacement guarantee', 'Replacement available if the fit is wrong', 1),
])

edit('what-we-do/data/analytics-bi/index.html', [
 ('GDPR, NDPR, SOC 2 readiness, and ISO 27001 alignment.', 'GDPR and NDPR requirements.', 1),
], [
 (r'<div class="ip-badge-card">\s*<div class="ip-badge-shield">.*?</div>\s*<strong>SOC 2</strong>\s*<span>.*?</span>\s*</div>\s*', ''),
 (r'<div class="ip-badge-card">\s*<div class="ip-badge-shield">.*?</div>\s*<strong>ISO 27001</strong>\s*<span>.*?</span>\s*</div>\s*', ''),
])

edit('insights/faq/index.html', [
 ('94% of our engagements meet or beat their agreed delivery milestones. We achieve this through', 'We aim to meet every agreed delivery milestone. We do this through', 2),
 ('What is your on-time delivery rate?', 'How do you keep projects on schedule?', 2),
 ('94% of engagements meet or beat milestones', 'Milestones agreed in each statement of work', 1),
 ('we provide a written estimate of the impact on time and budget within 48 hours.', 'we provide a written estimate of the impact on time and budget promptly.', 2),
])
print('ok')

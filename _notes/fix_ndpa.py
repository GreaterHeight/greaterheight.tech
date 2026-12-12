#!/usr/bin/env python3
"""12 Dec 2026: replace repealed NDPR references with the Nigeria Data Protection Act 2023 (NDPA), soften 'compliant'
claims to 'designed around', and add a Nigerian-law section to the privacy policy and GDPR notice.
Facts used: NDPA assented 12 June 2023; regulator is the NDPC; GAID 2025 took effect 19 Sept 2025 and repealed the NDPR;
penalty up to the greater of N10m or 2% of preceding year's gross revenue (controllers/processors of major importance).
Not legal advice: the legal-page wording still needs review by a Nigerian data-protection lawyer."""
import os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def edit(path, reps):
    s = open(path, encoding='utf-8').read(); ch = 0
    for old, new, n in reps:
        c = s.count(old)
        if c == 0 and new in s: continue
        assert c == n, (path, old[:70], c); s = s.replace(old, new); ch += 1
    open(path, 'w', encoding='utf-8').write(s); return ch

R = {
'industries/index.html': [("GDPR, NDPR, PCI-DSS, HIPAA — every sector's regulatory obligations are built into the architecture, not bolted on afterwards.",
  "GDPR, the Nigeria Data Protection Act (NDPA), PCI-DSS and HIPAA: each sector's regulatory requirements are considered in the architecture from the start.", 1)],
'industries/public-sector/index.html': [
 ('privacy-by-design architecture aligned to NDPR.', 'privacy-by-design architecture informed by the Nigeria Data Protection Act (NDPA).', 1),
 ('NDPR-compliant data warehouses and policy dashboards that give', 'Data warehouses and policy dashboards, designed with the NDPA in mind, that give', 1),
 ('<h4>NDPR &amp; NITDA Compliance by Design</h4>', '<h4>NDPA &amp; NITDA Requirements by Design</h4>', 1)],
'industries/healthcare/index.html': [("Patient data handled in compliance with Nigeria's NDPR and applicable international standards,", "Patient data handled in line with Nigeria's Data Protection Act (NDPA) and applicable international standards,", 1)],
'what-we-do/data/analytics-bi/index.html': [
 ('We build to industry compliance standards — GDPR and NDPR requirements.', 'We design for industry compliance requirements such as GDPR and the Nigeria Data Protection Act (NDPA).', 1),
 ('<strong>NDPR</strong>\n                <span>Nigerian data protection</span>', '<strong>NDPA</strong>\n                <span>Nigerian data protection law</span>', 1)],
'what-we-do/data/cloud-solutions/index.html': [('PCI DSS and NDPC (Nigeria Data Protection Commission)', 'PCI DSS and the Nigeria Data Protection Act (NDPA)', 0)],
'insights/white-papers/index.html': [('CBN regulations, NDPR requirements, and PCI-DSS obligations', 'CBN regulations, NDPA requirements, and PCI-DSS obligations', 1)],
'insights/faq/index.html': [('template agreements that meet NDPR, GDPR, and sector-specific requirements.', 'template agreements drafted around the NDPA, GDPR and sector-specific requirements, which your own legal counsel should review.', 2)],
'case-studies/ai-telehealth/index.html': [
 ('AES-256 encrypted session recording with NDPR-compliant consent workflow', 'AES-256 encrypted session recording with a consent workflow designed around the NDPA', 1),
 ('AWS af-south-1 (Cape Town) data residency for Nigerian NDPR compliance', 'AWS af-south-1 (Cape Town) data residency, with cross-border transfer requirements under the NDPA to be assessed', 1),
 ('NDPR-aligned data subject rights: access, correction, and deletion workflows', 'Data subject rights workflows (access, correction and deletion) designed around the NDPA', 1)],
'insights/blog/data-engineering-african-enterprises/index.html': [
 ('In Nigeria, the Nigeria Data Protection Regulation (NDPR) and its successor framework (NDPA) set the legal baseline.',
  'In Nigeria, the Nigeria Data Protection Act 2023 (NDPA), together with the Nigeria Data Protection Commission\'s 2025 implementation directive, sets the legal baseline.', 2),
 ('Nigeria Data Protection Regulation (NDPR) enacted, establishing the baseline for personal data handling in Nigeria',
  'Year the Nigeria Data Protection Regulation (NDPR) was issued; it has since been replaced by the NDPA 2023 and the Commission\'s 2025 implementation directive', 1),
 ('Maximum fine for significant NDPR violations (or 2% of annual gross revenue, whichever is higher) under the NDPA',
  'Penalty ceiling under the NDPA for controllers and processors of major importance: the greater of this amount or 2% of the preceding year\'s gross revenue', 1),
 ('Maximum window for notifying NITDA of a personal data breach affecting Nigerian citizens under the NDPA',
  'Maximum window for notifying the Nigeria Data Protection Commission of a personal data breach likely to harm data subjects, under the NDPA', 1),
 ('''<a href="https://nitda.gov.ng/nit/wp-content/uploads/2019/01/NigeriaDataProtectionRegulation.pdf" target="_blank" rel="noopener noreferrer">NITDA, 'Nigeria Data Protection Regulation (NDPR)'</a>''',
  '''<a href="https://ndpc.gov.ng/wp-content/uploads/2025/07/NDP-ACT-GAID-2025-MARCH-20TH.pdf" target="_blank" rel="noopener noreferrer">Nigeria Data Protection Commission, 'NDPA General Application and Implementation Directive (GAID) 2025'</a>''', 1),
],
}
NDPA_SECTION = '''    <section class="content-section" aria-labelledby="nigerian-law-heading">
      <div class="container">
        <h2 id="nigerian-law-heading">Nigerian Data Protection Law</h2>
        <p>GreaterHeight Technologies Limited is a Nigerian company, and the Nigeria Data Protection Act 2023 (NDPA) applies to our processing of personal data. The Act is regulated by the Nigeria Data Protection Commission (NDPC). It replaced the earlier Nigeria Data Protection Regulation, which the Commission stopped applying when its 2025 implementation directive took effect.</p>
        <p>Where the NDPA applies, and subject to the conditions and exceptions in the Act, you may ask us for access to your personal data, ask us to correct or delete it, object to or ask us to restrict certain processing, withdraw consent where we rely on it, and ask for your data in a portable format. You also have the right to complain to the NDPC. To exercise these rights, contact us at <a href="mailto:info@mail.greaterheight.tech">info@mail.greaterheight.tech</a>.</p>
      </div>
    </section>

'''
for p, reps in R.items():
    if p == 'what-we-do/data/cloud-solutions/index.html':
        k = open(p, encoding='utf-8').read().count(reps[0][0]); reps = [(reps[0][0], reps[0][1], k)]
    print(p, edit(p, reps))

# legal pages
p = 'legal/privacy-policy/index.html'; s = open(p, encoding='utf-8').read()
if 'nigerian-law-heading' not in s:
    a = '    <section class="content-section" aria-labelledby="cookies-heading">'
    assert s.count(a) == 1; s = s.replace(a, NDPA_SECTION + a)
    s = s.replace('Last updated: October 2026.', 'Last updated: December 2026.'); open(p, 'w', encoding='utf-8').write(s)
p = 'legal/gdpr/index.html'; s = open(p, encoding='utf-8').read()
if 'nigerian-law-heading' not in s:
    a = '    <section class="content-section" aria-labelledby="changes-to-notice-heading">'
    if a not in s:
        import re
        m = re.search(r'    <section class="content-section"[^>]*>\s*<div class="container">\s*<h2 id="changes-to-notice-heading">', s); a = m.group(0)
    assert s.count(a) == 1; s = s.replace(a, NDPA_SECTION + a)
    s = s.replace('Last updated: October 2026.', 'Last updated: December 2026.'); open(p, 'w', encoding='utf-8').write(s)
print('legal ok')

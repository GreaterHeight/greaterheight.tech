#!/usr/bin/env python3 -I
"""
Standardise the <footer>…</footer> block across all content pages
to exactly match the Home page footer.
"""
import os
import sys

ROOT = '/home/claude/greaterheight.tech'
HOME = os.path.join(ROOT, 'index.html')

# ── Canonical footer (Home page, logo fixed to absolute path) ──────────────
CANONICAL_FOOTER = '''<footer>

  <!-- ── Offices bar ─────────────────────────────── -->

  <!-- ── Main footer body ───────────────────────── -->
  <div class="footer-main">
    <div class="wrap footer-grid">

      <!-- Col 1: Brand -->
      <div>
        <a href="/" class="footer-brand-logo" aria-label="GreaterHeight home">
          <img src="/assets/images/logo/greaterheight-logo.png" alt="GreaterHeight Technologies" width="160" height="44" class="logo-img">
        </a>
        <div class="footer-brand-tagline">...helping you succeed</div>
        <p class="footer-brand-p">AI-augmented engineering teams that ship production software. Lagos, Nigeria — serving the world.</p>
        <address class="footer-brand-addr">
          17B Debo Aina Street, Omole Phase 1<br>
          Ikeja, Lagos, Nigeria<br>
          <a href="tel:+2349139999700">+234 913 999 9700</a><br>
          <a href="mailto:info@mail.greaterheight.tech">info@mail.greaterheight.tech</a>
        </address>
      </div>

      <!-- Col 2: Company -->
      <div>
        <div class="footer-col-head">Company</div>
        <ul class="footer-col-list">
          <li><a href="/who-we-are/company-overview">Who We Are</a></li>
          <li><a href="/who-we-are/core-purpose-mission">Purpose &amp; Mission</a></li>
          <li><a href="/who-we-are/our-team">Leadership Team</a></li>
          <li><a href="/case-studies/">Case Studies</a></li>
          <li><a href="/insights">Insights</a></li>
          <li><a href="/culture/career-opportunities">Careers</a></li>
          <li><a href="/insights/testimonials">Clients &amp; Testimonials</a></li>
        </ul>
      </div>

      <!-- Col 3: Our Expertise -->
      <div>
        <div class="footer-col-head">Our Expertise</div>
        <ul class="footer-col-list">
          <li><a href="/what-we-do/engineering/custom-software">Software Product Engineering</a></li>
          <li><a href="/what-we-do/engineering/mobile-app">Application Development</a></li>
          <li><a href="/what-we-do/engineering/web-application">Web Application Development</a></li>
          <li><a href="/what-we-do/engineering/mobile-app">Mobile App Development</a></li>
          <li><a href="/what-we-do/engineering/cross-platform">Cross Platform App Development</a></li>
          <li><a href="/what-we-do/enterprise/iot">Internet of Things (IoT)</a></li>
          <li><a href="/what-we-do/enterprise/blockchain">Blockchain</a></li>
          <li><a href="/what-we-do/enterprise/digital-transformation">Digital Transformation</a></li>
          <li><a href="/what-we-do/data/engineering">Data Science &amp; Engineering</a></li>
          <li><a href="/what-we-do/data/cloud-solutions">Cloud Services</a></li>
          <li><a href="/what-we-do/ai/agents-automation">Artificial Intelligence &amp; ML</a></li>
        </ul>
      </div>

      <!-- Col 4: Digital Marketing -->
      <div>
        <div class="footer-col-head">Digital Marketing</div>
        <ul class="footer-col-list">
          <li><a href="/what-we-do/marketing/content">Content Development Services</a></li>
          <li><a href="/what-we-do/marketing/social-media">Social Media Marketing</a></li>
          <li><a href="/what-we-do/marketing/online-reputation">Online Reputation Management</a></li>
          <li><a href="/what-we-do/marketing/seo">Search Engine Optimisation</a></li>
          <li><a href="/what-we-do/marketing/ppc">Pay-Per-Click (PPC)</a></li>
          <li><a href="/what-we-do/marketing/link-building">Link Building Service</a></li>
          <li><a href="/what-we-do/marketing/display">Display Advertising Campaigns</a></li>
          <li><a href="/what-we-do/marketing/lead-gen">Lead Gen Campaign</a></li>
          <li><a href="/what-we-do/marketing/cro">Conversion Rate Optimisation</a></li>
          <li><a href="/what-we-do/marketing/pr">Digital PR</a></li>
          <li><a href="/what-we-do/marketing/personal-branding">Personal Branding</a></li>
        </ul>
      </div>

      <!-- Col 5: Clients + Industries -->
      <div>
        <div class="footer-col-head">Clients We Serve</div>
        <ul class="footer-col-list">
          <li><a href="/who-we-serve/individuals/">Individuals</a></li>
          <li><a href="/who-we-serve/businesses/">Businesses</a></li>
          <li><a href="/who-we-serve/organisations/">Organisations</a></li>
          <li><a href="/who-we-serve/nations/">Nations</a></li>
        </ul>
        <div class="footer-col-subhead">Industries</div>
        <ul class="footer-col-list">
          <li><a href="/industries/financial-technology/">Financial Technology</a></li>
          <li><a href="/industries/healthcare">Healthcare</a></li>
          <li><a href="/industries/telecoms">Telecommunications</a></li>
          <li><a href="/industries/oil-gas">Oil &amp; Gas</a></li>
          <li><a href="/industries/public-sector">Public Sector</a></li>
          <li><a href="/industries/retail-ecommerce">E-Commerce</a></li>
          <li><a href="/industries/education-elearning">Education</a></li>
        </ul>
      </div>

    </div>
  </div>

  <!-- ── Social + Resources ─────────────────────── -->
  <div class="footer-lower">
    <div class="wrap footer-lower-inner">
      <div>
        <div class="footer-follow-label">Follow Us</div>
        <div class="footer-social-row">
          <a href="https://www.facebook.com/greaterheighttech" target="_blank" rel="noopener" aria-label="Facebook">
            <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M18 2h-3a5 5 0 00-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 011-1h3z"/></svg>
          </a>
          <a href="https://twitter.com/greaterheightng" target="_blank" rel="noopener" aria-label="X / Twitter">
            <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M23 3a10.9 10.9 0 01-3.14 1.53 4.48 4.48 0 00-7.86 3v1A10.66 10.66 0 013 4s-4 9 5 13a11.64 11.64 0 01-7 2c9 5 20 0 20-11.5a4.5 4.5 0 00-.08-.83A7.72 7.72 0 0023 3z"/></svg>
          </a>
          <a href="https://www.linkedin.com/company/greaterheight-tech" target="_blank" rel="noopener" aria-label="LinkedIn">
            <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M16 8a6 6 0 016 6v7h-4v-7a2 2 0 00-2-2 2 2 0 00-2 2v7h-4v-7a6 6 0 016-6z"/><rect x="2" y="9" width="4" height="12"/><circle cx="4" cy="4" r="2"/></svg>
          </a>
          <a href="https://www.instagram.com/greaterheighttech" target="_blank" rel="noopener" aria-label="Instagram">
            <svg viewBox="0 0 24 24" aria-hidden="true"><rect x="2" y="2" width="20" height="20" rx="5"/><path d="M16 11.37A4 4 0 1112.63 8 4 4 0 0116 11.37z"/><line x1="17.5" y1="6.5" x2="17.51" y2="6.5"/></svg>
          </a>
          <a href="https://www.youtube.com/@greaterheighttech" target="_blank" rel="noopener" aria-label="YouTube">
            <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M22.54 6.42a2.78 2.78 0 00-1.95-1.96C18.88 4 12 4 12 4s-6.88 0-8.59.46a2.78 2.78 0 00-1.95 1.96A29 29 0 001 12a29 29 0 00.46 5.58A2.78 2.78 0 003.41 19.6C5.12 20 12 20 12 20s6.88 0 8.59-.46a2.78 2.78 0 001.95-1.95A29 29 0 0023 12a29 29 0 00-.46-5.58z"/><polygon points="9.75 15.02 15.5 12 9.75 8.98 9.75 15.02"/></svg>
          </a>
        </div>
      </div>
      <div>
        <div class="footer-resources-label">Resources &amp; Other Useful Links</div>
        <div class="footer-resources-links">
          <a href="/insights/blog">Blog and Articles</a><span class="sep">|</span>
          <a href="/insights/events">Events, News &amp; Technologies</a><span class="sep">|</span>
          <a href="/insights/white-papers">White Papers</a><span class="sep">|</span>
          <a href="/insights/webinars">Webinar for Learning</a><span class="sep">|</span>
          <a href="/insights/brochure">Brochure</a><span class="sep">|</span>
          <a href="/insights/videos">Videos Articles for Learning</a><br>
          <a href="/partners">Become a Partner</a><span class="sep">|</span>
          <a href="/why-nigeria">Why Nigeria?</a><span class="sep">|</span>
          <a href="/insights/faq">FAQs</a><span class="sep">|</span>
          <a href="/legal/disclaimer">Disclaimer</a><span class="sep">|</span>
          <a href="/legal/gdpr">GDPR Compliance</a>
        </div>
      </div>
    </div>
  </div>

  <!-- ── Copyright bar ──────────────────────────── -->
  <div class="footer-copyright">
    <div class="wrap footer-copyright-inner">
      <span>&copy; 2026 GreaterHeight Technologies. All Rights Reserved.</span>
      <div class="footer-copyright-policy">
        <a href="/legal/privacy-policy">Privacy Policy</a>
        <a href="/legal/terms">Terms of Use</a>
        <a href="/legal/disclaimer">Disclaimer</a>
        <a href="/legal/cookies">Cookie Policy</a>
      </div>
      <span>Developed by <a href="/">GreaterHeight Technologies</a></span>
    </div>
  </div>

</footer>'''

FOOTER_START = '<footer>'
FOOTER_END   = '</footer>'

def process_file(path):
    with open(path, 'r', encoding='utf-8') as fh:
        content = fh.read()

    # Skip redirect stubs (no <footer> tag)
    if FOOTER_START not in content:
        return False, 'no-footer'

    start_idx = content.index(FOOTER_START)
    end_idx   = content.index(FOOTER_END, start_idx) + len(FOOTER_END)

    old_footer = content[start_idx:end_idx]
    if old_footer == CANONICAL_FOOTER:
        return False, 'already-canonical'

    new_content = content[:start_idx] + CANONICAL_FOOTER + content[end_idx:]

    with open(path, 'w', encoding='utf-8') as fh:
        fh.write(new_content)

    return True, 'updated'


def main():
    changed = []
    skipped_redirect = []
    already_ok = []
    errors = []

    for dirpath, _dirs, files in os.walk(ROOT):
        if '.git' in dirpath:
            continue
        for fname in files:
            if fname != 'index.html':
                continue
            full = os.path.join(dirpath, fname)
            rel  = os.path.relpath(full, ROOT)

            # Skip the Home page (it is the reference)
            if rel == 'index.html':
                continue

            try:
                was_changed, reason = process_file(full)
                if was_changed:
                    changed.append(rel)
                elif reason == 'no-footer':
                    skipped_redirect.append(rel)
                elif reason == 'already-canonical':
                    already_ok.append(rel)
            except Exception as exc:
                errors.append((rel, str(exc)))

    print(f'\nResults:')
    print(f'  Updated      : {len(changed)}')
    print(f'  Already OK   : {len(already_ok)}')
    print(f'  No footer    : {len(skipped_redirect)}')
    print(f'  Errors       : {len(errors)}')

    if changed:
        print('\nUpdated files:')
        for f in sorted(changed):
            print(f'  {f}')

    if errors:
        print('\nErrors:')
        for f, e in errors:
            print(f'  {f}: {e}')

    return 0 if not errors else 1


if __name__ == '__main__':
    sys.exit(main())

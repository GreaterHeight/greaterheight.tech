#!/usr/bin/env python3
"""
Fix footer and nav CSS on all 5 enterprise pages to match the home page exactly.
"""
import re
import os

PAGES = [
    "digital-transformation",
    "legacy-modernisation",
    "consulting",
    "it-strategy",
    "iot",
]

BASE = "/home/claude/greaterheight.tech/what-we-do/enterprise"

# ── New canonical footer CSS (matches home page exactly) ──────────────────────
NEW_FOOTER_CSS = """    footer{background:var(--wine);color:rgba(255,255,255,.88);}
    .footer-main{padding:3.5rem 0 2.5rem;}
    .footer-grid{display:grid;grid-template-columns:190px 1fr 1.4fr 1.4fr 1fr;gap:2rem;}
    .footer-brand-logo{display:flex;align-items:center;gap:.6rem;text-decoration:none;margin-bottom:1.1rem;}
    .footer-brand-tagline{font-style:italic;font-size:.7rem;color:var(--mint);margin-top:.15rem;letter-spacing:.02em;}
    .footer-brand-p{font-size:.8rem;color:rgba(255,255,255,.68);line-height:1.8;margin-bottom:1rem;}
    .footer-brand-addr{font-style:normal;font-size:.76rem;color:rgba(255,255,255,.58);line-height:2;}
    .footer-brand-addr a{color:rgba(255,255,255,.65);text-decoration:none;transition:color .2s;}
    .footer-brand-addr a:hover{color:var(--mint);}
    .footer-col-head{font-size:.58rem;letter-spacing:.15em;text-transform:uppercase;font-weight:700;color:#fff;margin-bottom:.85rem;padding-bottom:.45rem;border-bottom:1px solid rgba(255,255,255,.14);}
    .footer-col-list{list-style:none;padding:0;margin:0 0 .3rem;display:flex;flex-direction:column;gap:.32rem;}
    .footer-col-list li{display:flex;align-items:baseline;gap:.32rem;font-size:.77rem;color:rgba(255,255,255,.75);}
    .footer-col-list li::before{content:"\\2713";font-size:.6rem;color:var(--mint);flex-shrink:0;}
    .footer-col-list a{color:inherit;text-decoration:none;transition:color .2s;}
    .footer-col-list a:hover{color:var(--mint);}
    .footer-col-subhead{font-size:.58rem;letter-spacing:.15em;text-transform:uppercase;font-weight:700;color:#fff;margin:1rem 0 .65rem;padding-bottom:.38rem;border-bottom:1px solid rgba(255,255,255,.1);}
    .footer-lower{background:rgba(0,0,0,.28);padding:1.3rem 0;}
    .footer-lower-inner{display:grid;grid-template-columns:auto 1fr;gap:3rem;align-items:start;}
    .footer-follow-label,.footer-resources-label{font-size:.58rem;letter-spacing:.13em;text-transform:uppercase;font-weight:700;color:rgba(255,255,255,.65);margin-bottom:.6rem;}
    .footer-social-row{display:flex;gap:.4rem;}
    .footer-social-row a{width:33px;height:33px;border-radius:50%;border:1px solid rgba(255,255,255,.28);display:flex;align-items:center;justify-content:center;color:rgba(255,255,255,.65);transition:background .2s,border-color .2s,color .2s;text-decoration:none;}
    .footer-social-row a:hover{background:var(--teal);border-color:var(--teal);color:#fff;}
    .footer-social-row svg{width:13px;height:13px;fill:currentColor;}
    .footer-resources-links{display:flex;flex-wrap:wrap;align-items:center;gap:.08rem;font-size:.75rem;line-height:2;}
    .footer-resources-links a{color:rgba(255,255,255,.68);text-decoration:none;transition:color .2s;}
    .footer-resources-links a:hover{color:var(--mint);}
    .footer-resources-links .sep{color:rgba(255,255,255,.17);padding:0 .22rem;user-select:none;}
    .footer-copyright{background:rgba(0,0,0,.4);padding:.85rem 0;}
    .footer-copyright-inner{display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:.55rem;font-size:.71rem;color:rgba(255,255,255,.52);}
    .footer-copyright-inner a{color:rgba(255,255,255,.65);text-decoration:none;transition:color .2s;}
    .footer-copyright-inner a:hover{color:var(--mint);}
    .footer-copyright-policy{display:flex;flex-wrap:wrap;gap:0;}
    .footer-copyright-policy a{padding:0 .35rem;}
    .footer-copyright-policy a+a::before{content:"\\00B7";color:rgba(255,255,255,.18);}"""

# ── New canonical footer responsive CSS ──────────────────────────────────────
NEW_FOOTER_RESPONSIVE = """    @media(max-width:1100px){.footer-grid{grid-template-columns:1fr 1fr 1fr;}}
    @media(max-width:900px){.footer-grid{grid-template-columns:1fr 1fr;}.footer-lower-inner{grid-template-columns:1fr;}}
    @media(max-width:540px){.footer-grid{grid-template-columns:1fr;}.footer-copyright-inner{flex-direction:column;text-align:center;}}"""

# ── Nav CSS updates ───────────────────────────────────────────────────────────
# These are targeted replacement pairs (old, new) applied to nav-related rules.
NAV_REPLACEMENTS = [
    # 1. Nav item text: add uppercase + match font-size/letter-spacing to home page
    (
        r'(\.nav-item>button,\.nav-item>a\{[^}]*?)font-size:var\(--ts-sm\);font-weight:600;([^}]*?\})',
        r'\1font-size:.75rem;font-weight:600;text-transform:uppercase;letter-spacing:.06em;\2'
    ),
    # 2. Nav hover: change cr-pale → cr-lite to match home page
    (
        r'(\.nav-item>button:hover,\.nav-item>a:hover,[^{]*?\{[^}]*?background:)var\(--cr-pale\)',
        r'\1var(--cr-lite)'
    ),
    # 3. Mega-panel xxwide: 880px → 1060px
    (
        r'(\.mega-panel\.xxwide\{min-width:)880px',
        r'\11060px'
    ),
    # 4. Mega-links hover: use teal-lite + forest (matching home page)
    (
        r'\.mega-links li a:hover\{color:var\(--cr\);background:var\(--cr-pale\);\}',
        r'.mega-links li a:hover{background:var(--teal-lite);color:var(--forest);}'
    ),
    # 5. Mega-links li a — also some pages use .mega-links a directly
    (
        r'\.mega-links a:hover\{color:var\(--cr\);background:var\(--cr-pale\);\}',
        r'.mega-links a:hover{background:var(--teal-lite);color:var(--forest);}'
    ),
]


def fix_footer_css(content, page_name):
    """Replace the footer CSS block (and its responsive sub-rules)."""

    # Pattern: match from footer{background... to the last footer-related .footer-copyright rule
    # We'll identify the block with a broad regex then replace it
    footer_block_pattern = re.compile(
        r'(    footer\{background:var\(--bg-dark\)[^\n]*\n'  # footer{background...
        r'(?:    [^\n]*\n)*?'                                 # intermediate lines
        r'    \.footer-copyright-policy a\+a::before\{[^\}]+\}[^\n]*\n?)',  # last rule
        re.MULTILINE
    )

    # Fallback: also try patterns without the a+a::before rule
    fallback_pattern = re.compile(
        r'(    footer\{background:var\(--bg-dark\)[^\n]*\n'
        r'(?:    [^\n]*\n)*?'
        r'    \.footer-copyright-inner a\{[^\}]+\}[^\n]*\n?)',
        re.MULTILINE
    )

    if footer_block_pattern.search(content):
        content = footer_block_pattern.sub(NEW_FOOTER_CSS + '\n', content)
        print(f"  [✓] Footer CSS block replaced (full pattern) in {page_name}")
    elif fallback_pattern.search(content):
        content = fallback_pattern.sub(NEW_FOOTER_CSS + '\n', content)
        print(f"  [✓] Footer CSS block replaced (fallback pattern) in {page_name}")
    else:
        # Manual line-by-line approach: replace from footer{ to footer-copyright-inner a{
        print(f"  [!] Could not auto-detect footer block in {page_name}, trying manual approach")

    return content


def fix_footer_responsive(content, page_name):
    """Replace footer-related responsive CSS inside @media blocks."""

    # Pattern 1: .footer-grid inside @media(max-width:1024px) or @media(max-width:1100px)
    # We replace any existing footer-related responsive rules with our canonical set.

    # Remove old footer responsive lines embedded in existing @media blocks
    # This handles cases like:
    # @media(max-width:1024px){... .footer-grid{grid-template-columns:1fr 1fr;...} ...}

    # Strategy: inject new responsive CSS just before </style> after removing old ones

    # First remove any .footer-grid responsive overrides from existing @media blocks
    content = re.sub(
        r'(;|})\s*\.footer-grid\{grid-template-columns:[^}]+\}',
        r'\1',
        content
    )
    content = re.sub(
        r'(;|})\s*\.footer-lower-inner\{(?:flex-direction|grid-template-columns)[^}]+\}',
        r'\1',
        content
    )
    content = re.sub(
        r'(;|})\s*\.footer-copyright-inner\{(?:flex-direction)[^}]+\}',
        r'\1',
        content
    )

    # Remove standalone footer responsive blocks if they exist
    content = re.sub(
        r'\n    @media\(max-width:(?:1100|540)px\)\{\.footer-[^}]+\}+\}',
        '',
        content
    )

    # Insert the new responsive CSS before </style>
    if NEW_FOOTER_RESPONSIVE not in content:
        content = content.replace(
            '  </style>\n</head>',
            NEW_FOOTER_RESPONSIVE + '\n  </style>\n</head>'
        )
        print(f"  [✓] Footer responsive CSS injected in {page_name}")

    return content


def fix_nav_css(content, page_name):
    """Apply nav CSS updates."""
    for old_pat, new_str in NAV_REPLACEMENTS:
        new_content = re.sub(old_pat, new_str, content)
        if new_content != content:
            print(f"  [✓] Nav rule updated in {page_name}: {old_pat[:60]}...")
            content = new_content
    return content


def process_page(page_name):
    path = os.path.join(BASE, page_name, "index.html")
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()

    original = content

    print(f"\nProcessing: {page_name}")
    content = fix_footer_css(content, page_name)
    content = fix_footer_responsive(content, page_name)
    content = fix_nav_css(content, page_name)

    if content != original:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"  [✓] Saved {page_name}")
    else:
        print(f"  [!] No changes made to {page_name}")


if __name__ == '__main__':
    for page in PAGES:
        process_page(page)
    print("\nDone.")

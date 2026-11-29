#!/usr/bin/env python3
"""
fix_drawer2.py — Add Digital PR drawer section to the 21 pages that the
fix_drawer.py script could not handle (different drawer templates).

Covers:
  - AI pages (5):         compact inline drawer, no Digital Marketing section
  - Engineering pages (10): compact inline drawer, no Digital Marketing section
  - Enterprise pages (5): multi-line drawer, Digital Marketing with SEO/IoT as last link
  - marketing/digital-reputation-services: multi-line drawer, Social Media Marketing
    as last link but different indentation than what fix_drawer.py expected
"""

import os, re

ROOT = '/home/claude/greaterheight.tech'
ALREADY_DONE_MARKER = 'drawer-sub-head">Digital PR'

TARGETS = [
    'what-we-do/ai/agents-automation',
    'what-we-do/ai/augmented-development',
    'what-we-do/ai/consulting',
    'what-we-do/ai/generative-ai-llms',
    'what-we-do/ai/production-assurance',
    'what-we-do/engineering/cross-platform',
    'what-we-do/engineering/custom-software',
    'what-we-do/engineering/maintenance',
    'what-we-do/engineering/mobile-app',
    'what-we-do/engineering/mvp',
    'what-we-do/engineering/prototyping',
    'what-we-do/engineering/qa',
    'what-we-do/engineering/saas',
    'what-we-do/engineering/support',
    'what-we-do/engineering/web-application',
    'what-we-do/enterprise/consulting',
    'what-we-do/enterprise/digital-transformation',
    'what-we-do/enterprise/iot',
    'what-we-do/enterprise/it-strategy',
    'what-we-do/enterprise/legacy-modernisation',
    'what-we-do/marketing/digital-reputation-services',
]

DPR_LINKS_INLINE = (
    '<div class="drawer-sub-head">Digital PR &amp; Communication</div>'
    '<a href="/what-we-do/digital-pr-communication/">About e-RP</a>'
    '<a href="/what-we-do/digital-pr-communication/thought-leadership/">Thought Leadership</a>'
    '<a href="/what-we-do/digital-pr-communication/media-placement/">Media Placement</a>'
    '<a href="/what-we-do/digital-pr-communication/bundles/">PR Bundles</a>'
)

updated = []
failed = []

def add_dpr_before_drawer_close(content, path):
    """
    Strategy:
      1. Locate the What We Do drawer item.
      2. Find the last </a> inside its drawer-sub.
      3. Detect the indentation of that last </a> line.
      4. Insert the Digital PR block (with matching indentation) right after
         the last </a>, before the drawer-sub's closing </div>.
    """
    # Find start of What We Do drawer item
    btn_marker = 'What We Do <span>+</span></button>'
    btn_idx = content.find(btn_marker)
    if btn_idx == -1:
        return None, 'button marker not found'

    # Find the drawer-sub that immediately follows
    sub_start = content.find('<div class="drawer-sub"', btn_idx)
    if sub_start == -1:
        return None, 'drawer-sub not found'

    # We need to find the END of this drawer-sub.
    # Strategy: scan forward from sub_start, counting nested divs, until depth=0
    depth = 0
    i = sub_start
    end = -1
    while i < len(content):
        if content[i:i+4] == '<div':
            depth += 1
            i += 4
        elif content[i:i+6] == '</div>':
            depth -= 1
            if depth == 0:
                end = i  # position of </div> that closes the drawer-sub
                break
            i += 6
        else:
            i += 1

    if end == -1:
        return None, 'could not find closing </div> of drawer-sub'

    # The region to modify is content[sub_start:end+6]
    drawer_region = content[sub_start:end]  # up to but not including </div>

    # Find the last </a> in this region
    last_a_end = drawer_region.rfind('</a>')
    if last_a_end == -1:
        return None, 'no </a> found in drawer-sub'
    last_a_end += 4  # include the </a>

    # Detect indentation: look at the line containing the last </a>
    # Find the start of that line
    line_start = drawer_region.rfind('\n', 0, last_a_end)
    if line_start == -1:
        # Inline (no newlines) — compact format
        # Insert inline DPR links right after the last </a>
        new_region = drawer_region[:last_a_end] + DPR_LINKS_INLINE + drawer_region[last_a_end:]
    else:
        # Multi-line format — detect indentation
        line_start += 1  # skip the \n
        indent = ''
        for ch in drawer_region[line_start:]:
            if ch in (' ', '\t'):
                indent += ch
            else:
                break

        dpr_block = (
            f'\n{indent}<div class="drawer-sub-head">Digital PR &amp; Communication</div>'
            f'\n{indent}<a href="/what-we-do/digital-pr-communication/">About e-RP</a>'
            f'\n{indent}<a href="/what-we-do/digital-pr-communication/thought-leadership/">Thought Leadership</a>'
            f'\n{indent}<a href="/what-we-do/digital-pr-communication/media-placement/">Media Placement</a>'
            f'\n{indent}<a href="/what-we-do/digital-pr-communication/bundles/">PR Bundles</a>'
        )
        new_region = drawer_region[:last_a_end] + dpr_block + drawer_region[last_a_end:]

    # Replace in content
    new_content = content[:sub_start] + new_region + content[end:]
    return new_content, None


for rel_path in TARGETS:
    fpath = os.path.join(ROOT, rel_path, 'index.html')
    if not os.path.exists(fpath):
        failed.append((fpath, 'file not found'))
        continue

    with open(fpath, 'r', encoding='utf-8') as f:
        content = f.read()

    if ALREADY_DONE_MARKER in content:
        print(f'  SKIP (already done): {rel_path}')
        continue

    new_content, err = add_dpr_before_drawer_close(content, fpath)
    if err:
        failed.append((fpath, err))
        print(f'  FAIL: {rel_path} — {err}')
        continue

    # Verify the marker was inserted
    if ALREADY_DONE_MARKER not in new_content:
        failed.append((fpath, 'marker not found after insertion'))
        print(f'  FAIL: {rel_path} — marker missing after edit')
        continue

    with open(fpath, 'w', encoding='utf-8') as f:
        f.write(new_content)
    updated.append(rel_path)

print(f'\n✅ Updated: {len(updated)}')
print(f'❌ Failed:  {len(failed)}')

if failed:
    print('\nFailed pages:')
    for p, reason in failed:
        print(f'  {p}: {reason}')

# Spot-check one of each type
for sample in ['what-we-do/ai/consulting', 'what-we-do/enterprise/consulting',
               'what-we-do/marketing/digital-reputation-services']:
    p = os.path.join(ROOT, sample, 'index.html')
    with open(p) as f:
        txt = f.read()
    ok = ALREADY_DONE_MARKER in txt
    print(f'\nSpot-check ({sample}): Digital PR drawer present = {ok}')
    if ok:
        idx = txt.find(ALREADY_DONE_MARKER)
        print(f'  Context: ...{repr(txt[idx-30:idx+120])}...')

#!/usr/bin/env python3
"""Batch 3 follow-up: remaining comparative or absolute claims found by the residual scan. Idempotent."""
import os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
E = {
 'industries/retail-ecommerce': [(', consistently outperform adapted Western tools.', ', are better matched to local conditions than adapted Western tools.')],
 'industries/isvs-product-companies': [('No proprietary frameworks, no lock-in.', 'No proprietary frameworks, and open standards where possible.')],
 'industries/telecoms': [('that power Nigeria&#8217;s leading operators.', 'that power Nigeria&#8217;s operators.')],
 'who-we-are/processes/pricing-models': [('before build consistently come in closer to time and budget than those that do not.', 'before build tend to come in closer to time and budget than those that do not.'),
                                         ('typically pays for itself multiple times over in avoided re-work', 'helps to pay for itself through avoided re-work')],
 'who-we-are/processes/delivery-models': [('The investment in discovery consistently prevents far larger costs of poorly-scoped engagements.', 'The investment in discovery helps prevent the far larger costs of poorly-scoped engagements.')],
}
for d, reps in E.items():
    p = d + '/index.html'; s = open(p, encoding='utf-8').read()
    for old, new in reps:
        if new in s: continue
        assert s.count(old) == 1, (d, old[:60], s.count(old)); s = s.replace(old, new)
    open(p, 'w', encoding='utf-8').write(s)
print('ok')

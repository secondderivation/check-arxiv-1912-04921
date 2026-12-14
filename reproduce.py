# Offline replay of selected calculations on saved numerical evidence.
import json, hashlib, math
from decimal import Decimal
from pathlib import Path

def check(ok, label):
    if not ok:
        raise ValueError(label)

raw = Path(__file__).with_name('values.json').read_bytes()
check(hashlib.sha256(raw).hexdigest() == '664fe5aa2db838b34240019811f60f3268380c32c0cffe2bddf0f19f9e93c331', 'input fingerprint')
data = json.loads(raw)
means = data['mean_offsets_sigma']
ratios = data['width_ratios']
corr = data['correlation_differences']
check(len(means)==len(ratios)==len(corr)==5,'five parameters')
check(max(map(abs,means))<=0.1,'means')
check(all(0.95<=v<=1.05 for v in ratios.values()),'widths')
maximum=max(abs(corr[i][j]) for i in range(5) for j in range(i))
check(maximum<=0.03,'correlations')
print(max(map(abs,means)),maximum)
print('PASS: selected summary calculations')

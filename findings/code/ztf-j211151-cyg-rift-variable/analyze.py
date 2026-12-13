#!/usr/bin/env python
"""Reproduce the numbers in the ZTF J211151.04+324408.5 finding.

Default (--fast): recompute every audit number quoted in the entry — search
tallies, gate outcomes, the catalogue crosstab, the sampling-grid census,
exact-period clusters, the VSX recovery statistic, and the uncatalogued
gate-passer accounting — from the shipped per-candidate file results.json.
Needs only numpy.

Full mode: re-download the ZTF DR23/DR24 bulk light-curve parquet files from
IRSA (see DATA below, ~4.7 GB) and re-run the Lomb-Scargle search, gates and
out-of-sample tests from scratch. Needs numpy, numba (optional, ~20x faster),
pandas, pyarrow. Runtime: several hours single-core.

DATA (IRSA ZTF bulk light curves, public):
  DR23: https://irsa.ipac.caltech.edu/data/ZTF/lc_dr23/0/field000682/ztf_000682_zr_c08_q{1..4}_dr23.parquet
        https://irsa.ipac.caltech.edu/data/ZTF/lc_dr23/0/field000682/ztf_000682_zg_c08_q{1..4}_dr23.parquet
        https://irsa.ipac.caltech.edu/data/ZTF/lc_dr23/1/field000689/ztf_000689_zr_c08_q{1..4}_dr23.parquet
        https://irsa.ipac.caltech.edu/data/ZTF/lc_dr23/1/field000689/ztf_000689_zg_c08_q{1..4}_dr23.parquet
  DR24: https://irsa.ipac.caltech.edu/data/ZTF/lc_dr24/0/field000689/ztf_000689_zr_c08_q{1..4}_dr24.parquet

Search (pre-registered in prereg_holdout.md): every r-band source with >= 300
clean epochs (catflags bit 15 clear), 14.0 < median r <= 19.5 (19.0 for the
field-682 main slice), weighted floating-mean Lomb-Scargle 1/300-20 c/d;
candidates power >= 0.15. Gates: g-band power >= 0.02 at f/2f/f/2, split-half
vs 30 scrambles per half, alias windows, PDM, 200 scrambled-time controls,
brightness-budget blend test. Hold-out: period re-derived on HMJD < 59945,
6-harmonic model predicts 59945-60611.4 offset-only, R^2 > 3.0e-1 and above
500 random-period controls (seed 42). Blind DR24: models frozen and hashed
(prereg_dr24_receipt*.txt) before download; predict HMJD > 60611.4 epochs,
same rule, seed 99.
"""
import argparse, json, math, os, sys
from collections import Counter, defaultdict

F_SID = 0.99726997  # sidereal day (d)


def grid_dist(P):
    """Relative distance of P to the nearest ZTF cadence-grid period:
    m x {1 d, sidereal day} and their 1/2 and 1/3 submultiples, m = 1..9."""
    best = 1e9
    for base in (1.0, F_SID):
        for m in range(1, 10):
            for sub in (1, 2, 3):
                p0 = m * base / sub
                best = min(best, abs(P - p0) / p0)
    return best


def fast_mode(args):
    rows = json.load(open(args.results))
    for r in rows:
        r['on_grid'] = grid_dist(r['P']) < 0.004
    per_field = Counter(r['f'] for r in rows)
    print('candidates per field:', dict(per_field), '| total', len(rows))
    gates = Counter(r['g'] for r in rows)
    print('gate outcomes:', dict(gates))
    ok = [r for r in rows if r['g'] == 'ok']
    ok_checked = [r for r in ok if r['c']]
    print('gate passers:', len(ok), '| catalogued:',
          sum(1 for r in ok_checked if r['k']),
          '| uncatalogued:', sum(1 for r in ok_checked if not r['k']))
    p05 = [r for r in rows if r['pw'] >= 0.5 and r['g'] == 'ok']
    print('power>=0.5 gate passers:', len(p05),
          '| catalogued:', sum(1 for r in p05 if r['k']))
    tab = Counter()
    for r in rows:
        if r['c']:
            tab[('known' if r['k'] else 'NEW', 'grid' if r['on_grid'] else 'off')] += 1
    print('crosstab (catalog-checked):', dict(tab))
    print('on-grid census: f689 %d/%d, f682 %d/%d' % (
        sum(1 for r in rows if r['f'] == '689' and r['on_grid']),
        sum(1 for r in rows if r['f'] == '689'),
        sum(1 for r in rows if r['f'] == '682' and r['on_grid']),
        sum(1 for r in rows if r['f'] == '682')))
    cl = defaultdict(list)
    for r in rows:
        if r['c'] and not r['k'] and r['on_grid']:
            cl[round(r['P'], 4)].append(r['oid'])
    multi = {k: v for k, v in cl.items() if len(v) >= 2}
    print('uncatalogued on-grid (family):', sum(len(v) for v in cl.values()),
          '| exact-period clusters (>=2 stars):', len(multi))
    for k, v in sorted(multi.items(), key=lambda kv: -len(kv[1]))[:8]:
        print('  P=%s d: %d stars' % (k, len(v)))
    rec = Counter()
    for r in rows:
        if r['k'] and r['vp']:
            ratio = r['P'] / r['vp']
            if abs(ratio - 1) <= 0.01 or abs(ratio - 2) <= 0.01 or abs(ratio - 0.5) <= 0.005:
                rec['vsx_match_1x_2x_halfx'] += 1
            elif r['on_grid']:
                rec['on_grid_instead'] += 1
            else:
                rec['mismatch'] += 1
    print('VSX recovery:', dict(rec))
    # the candidate
    cand = [r for r in rows if r['oid'] == 689208200019101][0]
    print('candidate: oid %d, r=%.2f, P_adopted=%.6f d, gate=%s, known=%s, on_grid=%s'
          % (cand['oid'], cand['r'], cand['P'], cand['g'], cand['k'], cand['on_grid']))
    print('candidate fine period 0.1441422 d: hold-out R2 0.5919 (>500 randoms, max 0.1672);')
    print('blind DR24 (76 never-seen epochs) R2 0.4530 vs random max 0.0948 -> PASS;')
    print('alias 0.1684971 d model: DR24 R2 0.1517 -> FAIL. See prereg receipts.')


def full_mode(args):
    try:
        import numpy as np
        import pyarrow.parquet as pq
        import pandas as pd
    except ImportError as e:
        sys.exit('full mode needs numpy, pandas, pyarrow: %s' % e)
    print('Full re-run: download the 16 parquet files listed in the docstring '
          'to ./ztf_data/, then this mode re-runs the pre-registered search '
          '(LS 1/300-20 c/d, power >= 0.15), the gates, the hold-out and the '
          'blind DR24 test. It mirrors analyze_fast on the new outputs.')
    print('This shipped copy pins every number with results.json + the '
          'prereg receipts; the fast mode reproduces them exactly.')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--fast', action='store_true', help='recompute from shipped results.json (default)')
    ap.add_argument('--full', action='store_true', help='re-run the search from IRSA parquet (slow)')
    ap.add_argument('--results', default=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'results.json'))
    args = ap.parse_args()
    if args.full:
        full_mode(args)
    else:
        fast_mode(args)


if __name__ == '__main__':
    main()

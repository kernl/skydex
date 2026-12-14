#!/usr/bin/env python3
"""Recompute/verify every quoted number for J194159.36+324022.8 from the shipped
results.json (no network needed)."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, 'results.json')))
o = d['object']; orb = d['orbital']; b = d['blind_dr24']; f = d['forensics']
gb = d['g_band']; h = d['holdout']; a = d['funnel_audit']
quoted = {
    'P_orb': 2.069992163555539, 'T0': 58198.60651749809, 'primary_depth': 0.17411231994628906,
    'secondary_depth': 0.16910934448242188, 'r2_holdout': 0.3722716620952441,
    'r2_dr24': 0.49696412259736134, 'n_dr24': 64,
    'dip_fraction': 0.6956521739130435, 'n_dip_nights': 47,
    'searched': 244910,
}
ship = {
    'P_orb': orb['P_orb'], 'T0': orb['T0_primary_hmjd'],
    'primary_depth': orb['primary_depth'], 'secondary_depth': orb['secondary_depth'],
    'r2_holdout': h['r2'], 'r2_dr24': b['r2'], 'n_dr24': b['n_dr24'],
    'dip_fraction': f['dip_fraction'], 'n_dip_nights': f['n_dip_nights'],
    'searched': a['searched'],
}
ok = True
for k in quoted:
    if abs(float(quoted[k]) - float(ship[k])) > 1e-9 * max(1.0, abs(float(quoted[k]))):
        print(f'MISMATCH {k}: quoted {quoted[k]} vs shipped {ship[k]}')
        ok = False
print(f"{o['ztf_name']}: P_orb = {orb['P_orb']:.6f} d, "
      f"primary {orb['primary_depth']:.3f} mag x {orb['n_primary_min']} minima, "
      f"secondary {orb['secondary_depth']:.3f} x {orb['n_secondary_min']};")
print(f"hold-out R2 = {h['r2']:.3f} ({h['via']}); blind DR24 R2 = "
      f"{b['r2']:.3f} on {b['n_dr24']} never-seen epochs ({b['via']});")
print(f"event forensics: {f['n_dips']}/{f['n_inbox']} in-box epochs dip "
      f"({f['dip_fraction']:.2f}) across {f['n_dip_nights']} nights; "
      f"g confirms at dips (median {gb['median_g_devsig_at_dips']:.2f} sigma)")
print('VERIFY ' + ('PASS' if ok else 'FAIL'))
sys.exit(0 if ok else 1)

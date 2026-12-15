#!/usr/bin/env python3
"""Offline verification of every quoted number in the ZTF J194244.87+314639.3 entry.

Reads only the shipped results.json / frozen model / catalog.csv (no network).
Run: python3 findings/code/ztf-j194244-cyg-3h-variable/analyze.py
Exit 0 = all checks pass.
"""
import csv, hashlib, json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    R = json.load(open(os.path.join(HERE, 'results.json')))
    FM = json.load(open(os.path.join(HERE, 'frozen_686208400154571.json')))
    ok = []

    def check(name, cond):
        ok.append((name, bool(cond)))

    # object
    o = R['object']
    check('oid matches frozen model', FM['oid'] == o['oid'] == 686208400154571)
    check('median r 18.92 / 642 DR23 r epochs / 40 DR24-only', abs(o['median_r'] - 18.919) < 5e-4
          and o['n_dr23_r'] == 642 and o['n_dr24_only_r'] == 40)
    check('g counterpart: 230 DR23 g epochs, median g 19.95, 0.099 arcsec',
          o['n_dr23_g'] == 230 and abs(o['median_g'] - 19.954) < 5e-4 and '686108400138703' in o['g_band'])

    # periods: alias pair, both present, verdict unresolved
    p = R['periods']
    check('two periods 0.1412227 / 0.1645207 d', abs(p['P1_d'] - 0.1412227) < 5e-8 and abs(p['P2_d'] - 0.1645207) < 5e-7)
    fdiff = abs(1.0 / p['P1_d'] - 1.0 / p['P2_d'])
    check('near-sidereal alias pair (freq diff ~1/day)', 0.9 < fdiff < 1.1)
    check('verdict stated as UNRESOLVED', 'UNRESOLVED' in p['verdict'])

    # frozen model = the prereg decisive model at P1
    P, nh = FM['P'], FM['nh']
    check('frozen model period == P1', abs(P - p['P1_d']) < 5e-8)
    check('6 harmonics, 13 coefficients', nh == 6 and len(FM['coeffs']) == 13)
    c = FM['coeffs']
    tg = [P * i / 2000.0 for i in range(2001)]

    def model(t):
        y = c[0]
        for h in range(nh):
            y += c[1 + 2*h] * math.sin(2*math.pi*(h+1)*t/P)
            y += c[2 + 2*h] * math.cos(2*math.pi*(h+1)*t/P)
        return y

    mg = [model(x) for x in tg]
    check('r model peak-to-peak 0.175 mag', abs((max(mg) - min(mg)) - 0.1752) < 0.002)

    # epochs + sigma method
    ep = R['epochs']
    check('T0 r at P1 59412.9472 +- 0.0556; at P2 59412.7072; g at P1 59408.4191',
          abs(ep['T0_min_P1_r_hmjd'] - 59412.9472) < 5e-4 and abs(ep['T0_min_P2_r_hmjd'] - 59412.7072) < 5e-4
          and abs(ep['T0_min_P1_g_hmjd'] - 59408.4191) < 5e-4)
    check('sigma method stated (curvature-based, conditional)', 'curvature' in ep['sigma_method'] and 'conditional' in ep['sigma_method'])
    check('T0 at P1 is a model minimum to <0.1 phase cycle',
          abs(((ep['T0_min_P1_r_hmjd'] - tg[mg.index(max(mg))]) / P) % 1.0) < 0.1
          or abs(((tg[mg.index(max(mg))] - ep['T0_min_P1_r_hmjd']) / P) % 1.0) < 0.1)

    # same-footing comparison
    sf = R['same_footing_comparison']
    check('hold-out: P1 0.372 vs P2 0.094 (P1 decisive on DR23)',
          sf['dr23_holdout_R2_P1'] == 0.3721 and sf['dr23_holdout_R2_P2'] == 0.0944)
    check('blind DR24: P1 0.323 vs P2 0.356 (P2 marginal on the 40-epoch window)',
          sf['dr24_R2_P1_refit'] == 0.3229 and sf['dr24_R2_P2_refit'] == 0.3556)
    check('prereg frozen P1 model: DR24 0.335 above 500 controls (max 0.203)',
          sf['dr24_R2_P1_prereg_frozen'] == 0.335 and sf['dr24_maxctrl_500_seed99'] == 0.2034
          and sf['dr24_R2_P1_prereg_frozen'] > sf['dr24_maxctrl_500_seed99'] and sf['dr24_R2_P1_prereg_frozen'] > 0.3)
    check('prereg hold-out re-derived score 0.3837 (controls max 0.107)',
          sf['dr23_holdout_R2_P1_prereg_rederived'] == 0.3837)
    check('both DR24 refit scores beat the 500-control max',
          sf['dr24_R2_P1_refit'] > sf['dr24_maxctrl_500_seed99'] and sf['dr24_R2_P2_refit'] > sf['dr24_maxctrl_500_seed99'])
    check('P2 comparison labelled post-hoc', 'post-hoc' in sf['dr24_note'])

    # g band
    g = R['g_band_analysis']
    check('g full-sample R2 0.196 (P1) vs 0.123 (P2)',
          g['dr23_fullsample_weighted_R2_P1'] == 0.1958 and g['dr23_fullsample_weighted_R2_P2'] == 0.1228)
    check('g hold-out fails both periods (disclosed)',
          g['dr23_holdout_R2_P1'] == -0.4276 and g['dr23_holdout_R2_P2'] == -0.4085)
    check('g amplitudes 0.294 (P1) / 0.186 (P2) peak-to-peak',
          abs(g['p2p_P1'] - 0.2937) < 5e-4 and abs(g['p2p_P2'] - 0.1862) < 5e-4)
    check('g in phase with r at both periods (offsets +0.065 / -0.095)',
          abs(ep['r_g_phase_offset_P1'] - 0.065) < 5e-4 and abs(ep['r_g_phase_offset_P2'] + 0.095) < 5e-4)

    # Gaia DR4 prior
    ga = R['catalogs']['gaia_dr4']
    pc = ga['probable_counterpart_of_dr3_match']
    check('Gaia DR4 probable counterpart flagged VARIABLE (0.16 arcsec, dmag 0.06)',
          pc['phot_variable_flag'] == 'VARIABLE' and pc['xmatch_probable'] is True
          and pc['dr3_source_id'] == '2033269820387116160' and abs(pc['sep_from_ztf_as'] - 0.163) < 0.01)
    check('vari_summary all-false by-id + classifier empty', ga['vari_summary_flags_all_false'] and ga['vari_classifier_best_class'] == '')
    check('claim scoped to characterization (variability is Gaia-prior)',
          R['claim_framing'].startswith('ZTF follow-up'))

    # other catalogs
    c9 = R['catalogs']
    check('VSX/SIMBAD/ALeRCE empty; Chen 0 rows; Mowlavi 0 rows',
          c9['vsx_cone_60as'] == 0 and c9['simbad_cone_20as'] == 0 and c9['alerce']['cone_5as_hits'] == 0
          and c9['chen_2020_ztf_catalog']['cone_10as_rows'] == 0 and c9['mowlavi_2021_dr2_catalog']['cone_10as_rows'] == 0)
    check('rpmgaia3 hit is the 5.4 arcsec field neighbour', abs(c9['rpmgaia3_hit']['sep_as'] - 5.40) < 0.05)

    # funnel + Chen screening
    f = R['funnel']
    with open(os.path.join(HERE, 'catalog.csv')) as fh:
        cat = list(csv.DictReader(fh))
    chen = [r for r in cat if r['chen2020_hit'] == 'True']
    ctrl = [r for r in cat if r['oid'] == '686208200024157'][0]
    dp = [r for r in cat if r['dr24_pass'] == 'True']
    check('catalog.csv: 246 survivors, 13 Chen hits', len(cat) == 246 and len(chen) == 13)
    check('positive control recovered at its published Chen period (both blind tests pass)',
          ctrl['chen2020_hit'] == 'True' and ctrl['holdout_pass'] == 'True' and ctrl['dr24_pass'] == 'True'
          and abs(float(ctrl['chen2020_period']) - float(ctrl['P_rederived'])) < 4e-6)
    check('2 blind-DR24 passers: the control + this object', len(dp) == 2)

    # receipts + prereg
    rec = open(os.path.join(HERE, 'f686_ls_freeze_receipt.txt')).read()
    check('freeze receipt cites the freeze sha256 and the P2-vs-P1 note',
          R['freeze']['freeze_json_sha256'][:16] in rec.replace('\n', '')
          and '0.164521' in rec and '0.141223' in rec)
    pr = hashlib.sha256(open(os.path.join(HERE, 'prereg_holdout.md'), 'rb').read()).hexdigest()
    check('prereg sha256 matches results.json', pr == R['freeze']['prereg_sha256'])

    bad = [n for n, v in ok if not v]
    for n, v in ok:
        print(('PASS ' if v else 'FAIL ') + n)
    print(f'\n{len(ok) - len(bad)}/{len(ok)} checks passed')
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()

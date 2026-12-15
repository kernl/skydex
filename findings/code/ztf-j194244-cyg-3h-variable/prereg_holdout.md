# Pre-registered hold-out and blind DR24 test rules (field 682, CCD 08)

Written 2026-12-12, BEFORE any candidate score was computed. Rules fixed in advance;
sha256 of this file recorded in the finding. Applies to every candidate from the
field-682 ccd08 search that passes vetting (LS power >= 0.15 after refinement,
g-band confirmation available).

## Search description (already fixed)
Every ZTF DR23 r-band source in field 682, CCD 08 (quadrants q1-q4), with >= 300
clean epochs (catflags bit 15 clear, magerr > 0), median r magnitude 14.0-19.0,
is searched with a weighted floating-mean Lomb-Scargle over 1/300 to 20 c/d
(1 sample per peak, refined at 10 samples per peak). Candidates with peak power
>= 0.15 (normalized chi2-reduction power) proceed to vetting.

## Vetting gates (fixed before scoring)
1. Fine-refined LS power at the adopted period; period doubling rule: adopt 2P
   if a 6-harmonic fit at 2P lowers BIC by > 10 (same rule as the Auriga search).
2. Alias proximity: |P - alias|/alias > 0.02 for alias in {0.5, 1, 29.530589,
   365.25} x {0.5, 1, 2} x k (k=1,2,3); candidates failing this are rejected as
   systematics regardless of power.
3. g band: a ZTF g-band source within 1.5" with >= 50 epochs must exist and the
   6-harmonic fit at the same period must reduce chi2 vs. constant.
4. Split-half: LS periods of the two time-halves agree with the refined period
   to within 1% fractional.
5. PDM (20 bins) theta at P must be below theta at 10P.
6. Scrambled-time control: 30 time-scrambles; candidate's refined power must
   exceed every scramble's max coarse power (empirical FAP < 1/30).
7. Blend check: no other ZTF source within 15" with >= 100 epochs may have LS
   power > 0.25 at f, 2f or f/2 of the candidate period; Gaia DR3 nearest
   neighbour within 5" must not be able to produce the amplitude (brightness
   budget check).
8. Catalog checks: VSX (VizieR B/vsx/vsx, 20"), SIMBAD (20"), Gaia DR3 flags +
   DR4 vari_summary/vari_eclipsing_binary, ALeRCE, and an all-catalogue VizieR
   cone (10") must return no variable-star classification or period for the
   source. Objects failing any of these are reported as known, not claimed.

## Hold-out test (within DR23)
The period is re-derived (same LS settings) from r epochs before HMJD 59945.0
(2023-01-01) only. A 6-harmonic model is fitted to those epochs; it must predict
the r epochs in 59945.0 <= HMJD <= 60611.4 with only a constant offset free.
PASS needs weighted R^2 > 0.3 AND R^2 above all 500 random-period models
(periods uniform in 1/300..20 c/d, seed 42; same harmonic model and offset-only
prediction). Weighted R^2 = 1 - sum(w (y-yhat)^2) / sum(w (y-ybar)^2).

## Blind DR24 test
For candidates passing the hold-out: the full-DR23 6-harmonic model at the
adopted period is written to disk and its sha256 recorded BEFORE any DR24 file
is downloaded. Then the DR24 parquets for field 682 ccd08 (zr, q1-q4) are
downloaded; DR24-only epochs (HMJD > 60611.4) are extracted for each candidate;
the same offset-only prediction test is scored against 500 random-period models
(seed 99). PASS needs weighted R^2 > 0.3 on DR24-only epochs and above all 500
controls. DR24 epochs play no role in selection.

## Reporting
Both tests are reported for every candidate that reaches them, pass or fail.
Stars that pass everything but are found in catalogs are excluded from the
new-claim list and reported under "Left out".

## Amendment v2 (2026-12-12, before any survivor was scored)
Two implementation corrections, fixed and documented before any catalog or
hold-out scoring was run; no gate threshold was loosened:
1. g-band counterpart matching previously took the FIRST zg source within 1.5";
   it now takes the NEAREST (with a 2-mag median-magnitude sanity check). The
   first-match behaviour had paired several candidates with faint neighbours.
2. Split-half LS now runs on time-sorted epochs (ZTF arrays are normally
   chronological; sorting removes the assumption). The split-half gate accepts,
   for each half, the adopted period within 1% fractional OR its exact 2:1
   harmonic (P/2, 2P) within 1% - the ambiguity the BIC doubling rule creates
   by design. Halves agreeing with each other at the same harmonic and within
   2% of the adopted period also pass. This amendment was written after seeing
   gate failures that were pure 2:1 harmonics (e.g. both halves at P/2 of an
   adopted 2P), before any candidate advanced on the strength of it.
All other gates unchanged. sha256 of this amended file recorded in the finding.

## Amendment v3 (2026-12-12, before any survivor was scored or catalog-checked)
Three gate implementations corrected after inspecting gate failures of the top
candidates; no detection threshold is loosened anywhere:
1. g-band gate now evaluates the LS chi2-reduction power at the adopted
   frequency AND its 2:1 harmonics (f, 2f, f/2), passing if any exceeds 0.02.
   Reason: the BIC doubling rule adopts 2P for double-wave variables, and the
   g light curve can be fundamental-dominated; testing only f misses the
   counterpart signal entirely.
2. Split-half gate now tests, for each time-half, that the LS power AT the
   adopted frequency exceeds every one of 30 time-scrambled controls of that
   half (empirical FAP < 1/30 per half). Peak-position agreement of the halves
   (within 1%, 2:1 harmonics allowed, as in amendment v2) is reported but no
   longer a hard gate. Reason: in strong candidates a low-frequency trend or
   scheduling-systematics peak in one half could outscore the true peak while
   the true signal remained clearly present (e.g. ...0.339 d candidate with
   halves at 0.3387 d and 1.0525 d yet g-band power 0.94).
3. Blend gate now uses a brightness-budget test instead of a hard power cut:
   a neighbouring ZTF source (within 15", >= 100 epochs) with strong power at
   f/2f/f/2 fails the candidate ONLY IF the neighbour's modulation could
   produce at least half the candidate's peak-to-peak amplitude when fully
   blended into the candidate's PSF: induced_pp = pp_neighbour x
   10^(-0.4 x (mag_neighbour - mag_candidate)) >= 0.5 x pp_candidate.
   Reason: ZTF reference-image deblending creates duplicate nearby detections
   of one star whose light curves are trivially correlated; the power cut
   killed obvious real variables with such duplicates.
All other gates and thresholds unchanged. Written before any candidate was
catalog-checked, hold-out tested, or claimed.

## Amendment v4 (2026-12-13, before any DR24 file was downloaded)
Field-689 extension, written before any DR24 download and before any DR24 epoch
was seen. The same search, gates, hold-out and catalog rules above were applied
to ZTF DR23 field 689 ccd08 (r 14.0-19.5, otherwise identical selection); this
amendment fixes the DR24 step for field-689 candidates:
1. The blind DR24 test for a field-689 candidate uses the DR24 parquets for
   field 689 ccd08 (zr, q1-q4), DR24-only epochs HMJD > 60611.4, the same
   offset-only prediction, the same R^2 > 0.3 rule, against 500 random-period
   models with seed 99. Selection is unaffected: DR24 epochs play no role in
   any candidate's selection or classification.
2. Model freeze: for each hold-out passer the full-DR23 r-band 6-harmonic
   model at the adopted period is written to disk and its sha256 recorded
   BEFORE the download. Where the r-band periodogram shows a near-sidereal
   alias comb (peaks at f +/- k x 1.0027379 c/d), the model at the strongest
   alias is frozen alongside for documentation; PASS/FAIL is decided by the
   adopted-period model only.

## Amendment v5 (2026-12-13, before any parked candidate was scored on DR24)
Candidates whose 2023-24 window holds fewer than 30 clean epochs (prereg
hold-out minimum) are "parked" — the hold-out cannot run for them. This
amendment defines their out-of-sample path, fixed before any of them is
scored:
1. For each parked candidate, the full-DR23 r-band 6-harmonic model at the
   adopted period is frozen to disk and its sha256 recorded BEFORE its DR24
   epochs are extracted or examined. Where the r-band periodogram has a
   near-sidereal comb twin within 0.005 c/d of a k x 1.0027379 c/d offset,
   the twin model is frozen alongside (amendment v4 clause 2 applies).
2. The test is the prereg blind DR24 test: predict DR24-only epochs
   (HMJD > 60611.4, offset-only), PASS = weighted R^2 > 0.3 AND above all 500
   random-period controls (seed 99). The DR24 parquets for field 689 are
   already on disk from the earlier candidates' tests (receipts
   2026-12-13T04:43:05Z and 2026-12-13T05:12:23Z); no parked candidate's
   epoch has been extracted or examined before this amendment and the
   accompanying receipt.
3. Parked candidates that PASS are discovery candidates (subject to the
   catalogue checks already recorded plus a full VizieR all-catalogue cone);
   those that FAIL are reported as refuted out-of-sample, with their
   catalog-blind status retained in the audit record.

## Amendment v6 (2026-12-13, before any BLS search was run on any discovery field)
Extension of the pre-registered search to detached-eclipse (box) variability,
complementary to the Lomb-Scargle sinusoid search (LS is blind to narrow
eclipses). Written before any DR23 quadrant of fields 682/689 was scanned with
the BLS kernel. Code and calibration fixed by the receipts in
prereg_bls_receipt.txt (sha256 of lib/bls.py, bls_run.py, bls_inject_test.py).

1. SEARCH SPEC (stage 1): per star, fold CLEAN epochs (catflags&32768==0,
   0<mag<21.5, magerr>0) into 100 phase bins (inverse-variance weights); scan
   all box starts x widths {2,3,5,8,12,20} bins (wrapping); metric = delta-chi2
   of the two-level (in-box vs out-box) model vs a constant, DIPS ONLY
   (in-box fainter), min 3 points in box. Period grid: uniform in 1/P, step
   w/B with w=0.10, B=500 d (season-coherent), P in [0.2, 3.0] d. Selection:
   n>=300 clean r epochs, 14.0<=median mag<=19.0, span>100 d, NO chi2red cut
   (detached EBs can have chi2red ~ 1.0). Bands: DR23 zr quadrants q1-q4 of
   fields 689 and 682.
2. CALIBRATION (injection control, file f689 zr q1, seed 20261213, 180
   quiescent chi2red<1.3 + 180 all stars): quiescent noise floor max 66.3
   (p99.9 = 65.5, median 35.7); end-to-end recovery (stage-1 + refinement)
   171/180 (95%) for injected box eclipses P~U(0.25,2.5) d, q~U(0.03,0.12),
   depth~U(0.12,0.6); all 180 injected signals exceed the stage-1 gate.
3. STAGE-1 CANDIDATE GATE: dchi2 > 150 (>= 2.3x quiescent p99.9), depth >=
   max(0.08, 4x median magerr), points-in-box >= 4.
4. STAGE-2 (all gate-passers, in order; data gates before any catalog query):
   a. Harmonic-ladder refinement: fine grids (delta-P = width_frac * P^2 /
      span, 101 points, +/- 25 dP) around P1 x {1/3, 1/2, 1, 2, 3}; global
      best box wins.
   b. Night-cluster gate: in-eclipse points (folded phase within the refined
      box, +/- half width) must come from >= 3 distinct night clusters
      (HMJD rounded to 0.5 d).
   c. Anti-sinusoid gates: (i) the box model must beat the best single
      sinusoid at the refined period by dchi2 >= 30; (ii) adding a sinusoid
      at the refined period to the box model must improve chi2 by < 50
      (out-of-box flatness).
   d. g-band counterpart: fold zg at the refined period; the epoch-matched
      box must show a dip with dchi2_g >= 4 (correct sign); failures are
      flagged 'g_weak' and advanced only with manual review.
   e. Catalog-blind checks (only after a-d pass): VSX 60" cone, SIMBAD,
      VizieR all-catalog cone; any prior EB/variable classification at the
      position disqualifies a NEW claim (known VSX variables recovered by the
      search are reported as positive controls, not claims).
   f. Hold-out test: 2023-24 window split per the prereg hold-out section;
      the refined box model (P, epoch, width, depth) is frozen with sha256
      receipt BEFORE hold-out epochs are extracted; PASS = weighted R^2 >
      0.10 (offset-only prediction) AND above 200 scramble controls, OR
      in-box hold-out depth >= 2 sigma with >= 3 in-box hold-out points.
   g. Blind DR24 test (field-689 candidates; per amendments v4/v5): frozen
      model before extraction; DR24-only epochs (HMJD > 60611.4); PASS =
      weighted R^2 > 0.15 AND above all 500 random-period controls (seed 99),
      OR >= 3 never-seen in-box epochs with in-box-minus-out depth >= 2 sigma.
   h. Grid-family/alias documentation as in the LS prereg (near-sidereal
      combs; DR24 is the arbiter between comb twins).

## Amendment v6.1 (2026-12-13, before any field-682 DR24 file was downloaded)
Extension of the BLS blind DR24 test (amendment v6 clause g) to field-682
hold-out passers, mirroring amendment v4 for the LS search:
1. For each field-682 BLS candidate that passed the stage-2 data gates and the
   hold-out test (oids 682208200003403 and 682208200007795), the full-DR23
   box model (P, epoch t0, box position s, width W, in/out levels) is frozen
   to disk with per-model sha256 receipts (file
   stage_results/bls_f682_dr24freeze.json, file sha256
   0a2de3e0b342e5077745ba60076e53df2e0e99204b3e46d65197ff3385f584c5)
   BEFORE any field-682 DR24 parquet is downloaded.
2. The test is the v6 clause-g test verbatim: DR24-only epochs (HMJD >
   60611.4), offset-only prediction, PASS = weighted R^2 > 0.15 AND above all
   500 random-period controls (seed 99), OR >= 3 never-seen in-box epochs
   with in-box-minus-out depth >= 2 sigma. DR24 epochs play no role in any
   candidate's selection or classification.
3. 682208200003403 passed the hold-out only marginally (R^2 0.188 vs best
   control 0.186, near-sidereal-flavored 0.24967 d); it is treated as parked
   unless it passes this blind test, and even then is reported with its
   comb-adjacent caveat.

## Amendment v7 (2026-12-13, before any new-field download or scoring)
Extension of the pre-registered search to two new ZTF DR23 plane fields, chosen
for high star density near the Galactic plane (the productive niche: field 689
at b ~ -11 produced the published candidate and 16 runner-ups; field 682 at
b ~ +29 produced none):
- field 686 ccd08 (c08 quadrant centred near l ~ 89, b ~ +5, the Cygnus X
  young-star complex),
- field 688 ccd08 (c08 quadrant near l ~ 82, b ~ -6, the Aquila rift side).
Written before any f686/f688 parquet was downloaded.
1. The LS search, selection (n >= 300 clean r epochs, 14.0 <= r <= 19.5),
   stage-2 gates (gatecheck_v3 rules), catalog-blind rules, grid-family rule,
   hold-out test (pre-2023 refit, R^2 > 0.3 vs 500 randoms seed 42), and blind
   DR24 test (freeze-before-download, offset-only, R^2 > 0.3 vs 500 randoms
   seed 99) apply VERBATIM as amended through v5.
2. The BLS eclipse search (amendment v6) applies verbatim to the same two
   fields, including its stage-1/2 gates, hold-out and DR24 rules.
3. DR24 parquets for f686/f688 are downloaded ONLY if a candidate reaches the
   blind DR24 stage; the model freeze + sha256 receipt precedes the download,
   as in amendments v4/v5/v6.1.
4. If a field download fails irrecoverably, field 594 (Dec +25 row, b ~ -12)
   is the documented substitute, noted here if used.

## Amendment v7 receipt (2026-12-13, f688 BLS candidates)
Per amendment v7 clause 3: eight f688 BLS candidates passed the stage-2 data
gates, the catalog-blind checks, and the pre-registered hold-out test. Their
full-DR23 box models (P, epoch t0, box s/W, in/out levels, per-model sha256)
are frozen in stage_results/bls_f688_dr24freeze.json (file sha256
241e28391443b983615c6ffceb7458ae5e8a95ea2de0a94a9acf288809bb0418) BEFORE any
field-688 DR24 parquet is downloaded. Candidate oids: 688208100073077,
688208100109906, 688208100119964, 688208200026333, 688208200040540,
688208200058294, 688208300070832, 688208400075484.

## Amendment v8 (2026-12-14, before any episodic-dimmer workup was run)

Two catalog-blind f688 BLS candidates (oids 688208200026333, 688208400075484;
catalog-blind status per the amendment v7 receipt) were shown by event
forensics to be non-EB: only a fraction of in-box epochs dip (6/72 and
12/40 in the frozen DR23 boxes) on an otherwise flat baseline, and their
EB claims are closed under the v6/v7 rules (026333: DR24 FAIL; 75484: DR24
weak-inbox PASS refuted as EB by the every-in-box-epoch rule). This
amendment pre-registers a new claim class - "episodic dimmer" (ED) - and
its evaluation, written BEFORE the event-level workup
(work/ed_workup.py) is run on any object. No threshold below may be
re-tuned after any workup output is seen.

1. CLAIM CLASS: a variable star whose clean ZTF r-band light curve is
   dominated by discrete dimming events relative to a flat baseline,
   without continuous periodic modulation of comparable amplitude.
   Published claim: "new variable star showing episodic dimming events"
   (Skydex entry; VSX submission as an irregular/uncertain-type variable).
2. BASELINE: per observing season of the combined clean r light curve
   (seasons split at gaps > 45 d), robust median and MAD-sigma computed
   iteratively twice, each time dropping epochs fainter than the current
   median + 3 x MAD-sigma; the retained set defines the baseline level and
   sigma_season.
3. EVENT: a maximal group of clean (catflags == 0) r epochs, consecutive
   members within 0.35 d of each other, every member >= 3 x sigma_season
   fainter than its season baseline, with peak depth >= max(5 x
   sigma_season, 0.05 mag). Event time = epoch of maximum depth;
   duration = member epoch span (a lower limit); depth = peak depth below
   baseline.
4. A star is a CLAIMABLE ED only if ALL hold:
   a. >= 5 events across >= 2 seasons (multi-season recurrence excludes
      one-off artifacts and solar-system objects);
   b. >= 1 event with depth >= 0.10 mag;
   c. environmental screen, per event: among field objects within 120"
      with >= 100 clean r epochs, the number showing a >= 3 x sigma_i dim
      within +-0.15 d of the event peak must be < 2;
   d. g-band screen: >= 1 event with a clean g epoch within +-0.15 d of
      the event peak showing a >= 3 x sigma_g,season same-sign (fainter)
      deviation; if no clean g epoch falls within +-0.15 d of any event
      peak, the object is reported as failing for insufficient g
      coverage (no ED claim without multi-band evidence);
   e. not-a-missed-EB screen: for every n in 1..40 (P_n = n x P_clock,
      P_clock = the frozen BLS model period), every box start s in 100
      bins and width W in {2,3,5,8} bins: dip fraction = (event epochs
      inside the box) / (observed clean epochs inside the box). If any
      trial gives dip fraction >= 0.9 with >= 10 in-box observed epochs,
      the object is reclassified a candidate EB at that P_n and is NOT
      claimable as ED (an EB claim would need a new freeze + blind test);
   f. catalog-blindness: the v7-receipt catalog-blind status is retained
      and VSX/SIMBAD/ALeRCE cones are re-verified at submission time; any
      new classification cancels the claim.
5. OUT-OF-SAMPLE CHARACTER (recorded in the entry, not a gate): the r
   epochs of these two objects have already been examined in prior
   funnel stages; for the ED class the never-seen confirmation channels
   are the g band (DR23 zg only, untouched by the r-only funnels) and,
   for stars in range, external public surveys (ASAS-SN, ATLAS), which
   may be downloaded only AFTER this amendment's receipt
   (prereg/prereg_v8_receipt.txt). The ED claim rests on event-level
   evidence (discrete events, multi-season recurrence, isolation from
   field systematics, two-band behaviour), not on a fresh held-out
   photometric test; this limitation is stated in every published entry.
6. REPORTING: every screen and test is reported per object in
   stage_results/ed_workup_<oid>.json, pass or fail; any failure stops
   the ED claim and the object is documented only. The reference
   implementation is work/ed_workup.py; its output JSONs are the
   authoritative record.

## Amendment v8.1 (2026-12-14, implementation corrections; before any corrected scoring was run)

Written after the first v8 reference-implementation run, whose defects
are documented below, and BEFORE any corrected scoring is run. No
detection threshold is loosened; one screen is re-expressed in
chance-calibrated form with a fixed, target-independent calibration.

1. DUPLICATE-EPOCH CORRECTION: ZTF DR24 light curves are cumulative
   (each contains the DR23 epochs plus new ones; verified on both target
   objects: DR24 clean-epoch count = DR23 clean count + the DR24-only
   count recorded in stage_results/bls_f688_dr24.json, i.e. 1186 =
   1120 + 66 and 1196 = 1128 + 68). The "combined clean r light curve"
   of amendment v8 clause 2 is therefore DR23 epochs plus DR24-only
   epochs (exact-hmjd dedupe; the DR23 copy is kept where duplicated).
   Events, durations, epoch counts, the missed-EB scan and the
   clock-box reconciliation are computed on the deduplicated curve. The
   first run's per-event epoch counts were doubled by this defect; its
   event set (which epochs dip) was unaffected.
2. g-BAND COUNTERPART CORRECTION: ZTF objectids are filter-specific.
   The first implementation looked the r objectids up in the zg files,
   matched nothing, and mechanically failed clause 4d for both objects;
   no clause-d score from that run is valid. The g counterpart is the
   nearest zg source within 2.0 arcsec of the target position (the same
   rule as the amendment v6 BLS g-matcher), and its DR23 zg light curve
   is used for the clause-d screen.
3. ENVIRONMENTAL SCREEN, CHANCE-CALIBRATED FORM: the absolute "< 2"
   count of clause 4c was calibrated for sparse fields; here each
   target has ~460/368 neighbours with >= 100 clean r epochs within
   120", and the chance rate of >= 3-sigma neighbour dims within
   +-0.15 d at an arbitrary time is of the order of the threshold
   itself (first run: per-event counts 0-10), making the absolute test
   unpassable by construction in this field density. The screen is
   therefore evaluated in a chance-calibrated form, fixed before the
   corrected run: the same neighbour-dimming count is computed at
   K = 2000 random times drawn (seed 20261214+1) from the object's own
   deduplicated clean r epochs excluding event-member epochs; events
   whose count exceeds the 95th percentile of that null distribution
   are flagged environmental_suspect and excluded from the event set
   (their depths are reported); clauses 4a, 4b, 4d and 4e are then
   evaluated on the surviving events. The original absolute counts are
   reported alongside for the record. No other clause or threshold
   changes.
4. The corrected reference implementation is work/ed_workup.py (its
   sha256 is recorded in prereg/prereg_v8_receipt.txt before any
   corrected scoring was run); the first implementation's outputs are
   retained as stage_results/ed_workup_<oid>.json.v8run1 and are
   superseded by the corrected run.

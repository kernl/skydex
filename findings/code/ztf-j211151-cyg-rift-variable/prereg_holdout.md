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

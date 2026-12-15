---
id: ngc1567-se-brightness-break
name: NGC 1567 southeast surface-brightness break
short_description: "Euclid VIS and DECam reproduce a localized southeast brightness break; its origin is unresolved."
claim: "Independent Euclid and DECam observations reproduce a localized southeast change in the radial surface-brightness profile of NGC 1567 near 85 arcsec from its centre."
claim_type: recovery
kind: outer-galaxy photometric structure
moving: false
discoverer: "@kernl"
github: kernl
discovered_date: "2026-12-15"
viewer: figure
images:
  figure: findings/assets/ngc1567-se-brightness-break/profiles.webp
  cutout: findings/assets/ngc1567-se-brightness-break/legacy-context.webp
  cutout_label: "Legacy Surveys / D. Lang (Perimeter Institute) · DR10 · north up, east left"
  figure_caption: "Legacy Surveys / D. Lang (Perimeter Institute), plus measured Euclid and DECam profiles. Solid profiles are data; dashed profiles come from a smooth two-galaxy model fitted outside the target sector."
  crosshair: false
  fov_arcsec: 256
coords:
  ra_deg: 65.286489
  dec_deg: -48.254697
identifiers:
  - "NGC 1567"
  - "ESO 202-010"
  - "2MASX J04210873-4815174"
summary_rows:
  - label: "Target sector"
    value: "PA 100–140° east of north"
  - label: "Shoulder before the drop"
    value: "76–84 arcsec"
  - label: "Steepest drop"
    value: "85 arcsec in both Euclid visit groups"
    dim: "83–89 arcsec across the tested Euclid/DECam groups"
  - label: "Interpretation"
    value: "Localized photometric break; origin unresolved"
reproduce:
  command: "python3 findings/code/ngc1567-se-brightness-break/reproduce.py"
  data_inputs: "Euclid DR1-Foundation VIS/NISP via NASA/IPAC IRSA; DESI Legacy Imaging Surveys DR10 brick 0653m482; NOIRLab Astro Data Archive DECam CCDs. Public product locators are in provenance.json."
  files:
    - {path: "findings/code/ngc1567-se-brightness-break/reproduce.py", label: "Recompute primary contrasts, gradient radii and control/injection summaries"}
    - {path: "findings/code/ngc1567-se-brightness-break/visit-cells.csv", label: "Masked 2 arcsec by 5 degree cells for tested visit groups"}
    - {path: "findings/code/ngc1567-se-brightness-break/euclid-split.csv", label: "Euclid visit contrasts and rotated controls"}
    - {path: "findings/code/ngc1567-se-brightness-break/decam-split.csv", label: "PSF-matched DECam split contrasts and rotated controls"}
    - {path: "findings/code/ngc1567-se-brightness-break/delve-test.csv", label: "External-to-brick 2013 DECam checks and tighter masks"}
    - {path: "findings/code/ngc1567-se-brightness-break/injections.csv", label: "Euclid and DECam visit-group sensitivity checks"}
    - {path: "findings/code/ngc1567-se-brightness-break/delve-injections.csv", label: "2013 DECam injection outcomes"}
    - {path: "findings/code/ngc1567-se-brightness-break/shape.csv", label: "Projected edge versus smooth taper fit scores"}
    - {path: "findings/code/ngc1567-se-brightness-break/provenance.json", label: "Public archive locators, exposure IDs and STRRINGS attribution"}
    - {path: "findings/code/ngc1567-se-brightness-break/methods.md", label: "Reduction and verification notes"}
    - {path: "findings/code/ngc1567-se-brightness-break/follow-up.md", label: "Additional archives and MUSE feasibility, not evidence for the claim"}
    - {path: "findings/code/ngc1567-se-brightness-break/coadd-model-tests.csv", label: "Coadd model family and rotated-control measurements"}
    - {path: "findings/code/ngc1567-se-brightness-break/coadd-multiband.csv", label: "Exploratory eight-band shared-geometry comparisons"}
    - {path: "findings/code/ngc1567-se-brightness-break/euclid-crossfit.json", label: "Held-out Euclid profile losses"}
    - {path: "findings/code/ngc1567-se-brightness-break/decam-crossfit.json", label: "Held-out DECam profile losses"}
    - {path: "findings/code/ngc1567-se-brightness-break/slopes.csv", label: "Direct slope tests on image profiles"}
    - {path: "findings/code/ngc1567-se-brightness-break/muse-etc-snr.csv", label: "MUSE exposure-time model, not observations"}
    - {path: "findings/code/ngc1567-se-brightness-break/muse-simulations.csv", label: "Synthetic two-component recovery grid"}
    - {path: "findings/code/ngc1567-se-brightness-break/muse-null-controls.csv", label: "Synthetic false-alarm controls"}
credit:
  observed_by: "ESA Euclid mission and Euclid Consortium; Blanco/DECam observing teams; public archives at NASA/IPAC IRSA and NSF NOIRLab"
  measured_by: "@kernl"
  found_by: "@kernl (this photometric characterization only; prior galaxy-level morphology credited to Sola et al.)"
data:
  survey: "Euclid; DESI Legacy Imaging Surveys; NOIRLab DECam archive"
  release: "Euclid DR1-Foundation; Legacy Survey DR10; individual public DECam exposures"
  usage_rules: "Archive and program acknowledgments are in the narrative and provenance. Legacy Surveys viewer imagery is CC BY 4.0 with required visible attribution."
known_check:
  date: "2026-12-15"
  sources:
    - "NED and SIMBAD host/pair identification"
    - "Sola et al. (2025), STRRINGS electronic Table 1 and published stream-region supplement"
    - "Arp & Madore southern peculiar-galaxy atlas (AM 0419-482)"
    - "Couto da Silva & de Souza (2006), galaxy pair P223a/b"
    - "Skydex text and pull request searches"
  result: "Known interacting system with prior tidal-morphology votes. The STRRINGS row does not localize those votes; this entry does not assert morphological novelty or priority for the measured edge."
reported_to: "not yet"
---

## Scope

This is a measurement of a specific location in a previously studied galaxy, not the discovery of a new object or a newly identified tidal shell. The analysis grew out of the [Skydex search for faint extragalactic tidal features](https://skydex.org/hunts). This entry is standalone and intentionally not tagged as a successful submission to that hunt.

## Evidence

1. **Euclid:** six DR1-Foundation VIS visits form two disjoint groups of three. Both show a local shoulder inside a steepening of the southeast radial profile. The steepest sampled drop occurs near 85″ in both. Group subtraction leaves a near-zero shoulder contrast. The visits are disjoint from one another, not independent of selection on the original mosaic.
2. **DECam:** different dates and CCDs reproduce the profile change in PSF-matched *g* data in two groups. A two-exposure *r* split supports the localization, but only two comparison sectors survived the common coverage and mask. These are not treated as equally calibrated confirmation.
3. **Additional photons:** two 90 s DECam *g* exposures from 2013-01-08 (166752/S30 and 166762/S20) are absent from the local DR10 brick input list. The steepest sampled drops are 87″ and 85″; both contrasts exceed their six rotated controls. The exposures are from one night and one camera, and the archive route did not supply their weight and data-quality maps. This is a conservative cross-check, not an independent observatory, an absolute calibration, or survey-level statistical validation.
4. **Model comparison:** a direct slope-change diagnostic also recovers the edge without subtracting a galaxy model. A projected shell-like fold and a smooth, non-caustic outer taper both improve over a no-feature baseline. Late VIS prefers the fold slightly, all four held-out DECam *g* radial blocks prefer the taper by mean squared error, and *r* is mixed. Photometry does not distinguish these interpretations.

## Measured

The centre is ICRS (65.28648862°, −48.25469660°). The fixed sector is PA 100–140° (north through east). The shoulder range is 76–84″, with reference ranges 62–70″ and 90–98″. For each 5° sector, take the median surface brightness in 2″ radial cells for each range. Subtract the average of the two reference medians from the shoulder median, then take the median across valid sectors. The same operation on **data minus model at cell level** gives the residual contrast; the residual is not necessarily the difference of the two reported median contrasts.

| Data group | Visit or exposure IDs | Observed contrast | Residual contrast | Maximum control residual | Steepest drop |
| --- | --- | ---: | ---: | ---: | ---: |
| Euclid VIS, 2024 Aug–Sep | 3114, 3202, 3618 | 0.02196 | 0.03099 | 0.00858 | 85″ |
| Euclid VIS, 2025 Jan | 5626, 5850, 5999 | 0.02196 | 0.03089 | 0.00984 | 85″ |
| DECam *g*, 2016–17 | 604432, 621956 | 0.00991 | 0.01456 | 0.00303 | 83″ |
| DECam *g*, 2018 Dec | 799841 | 0.01177 | 0.01461 | 0.00276 | 83″ |
| DECam *g*, 2013 Jan, S30 | 166752 | 0.00926 | 0.01326 | 0.00459 | 87″ |
| DECam *g*, 2013 Jan, S20 | 166762 | 0.00958 | 0.01432 | 0.00317 | 85″ |

Contrasts are approximately nanomaggies per square arcsecond within each filter; they are not absolute surface photometry or colours of a distinct component. Broader masks retain positive 2013 residual contrasts (0.01169 and 0.01270) with seven valid sectors each. The two nominal DECam *r* drops are 87″ and 89″ (604431 and 797962). A marker at 85″ identifies the best-repeated Euclid radius, not an error bar or a precise physical shell radius.

## Inferred

The SE profile exhibits a reproducible localized brightness break. Different observing dates, detectors, telescopes and a model-free statistic reduce concern about any one observation or smooth-fit choice producing the result. They do not prove that the emitting material lies at the galaxy distance, identify an individual stellar population, or distinguish a shell from an outer halo transition, overlapping companion light or a foreground component.

## Confidence and scope of testing

- Discovery geometry was chosen from inspected VIS and optical mosaics. A broader southern feature considered during exploration was not retained. The final aperture and comparison tests were fixed before targeted model fits and before the split images were evaluated, not before selecting this galaxy or sector. Controls are rotated sections of the same field, not independent trials. No p-value, discovery significance, or completeness is claimed.
- The smooth model includes both galaxies, low-order angular variation, a sky model and approximate stellar wings. Visit masks, coverage, halo flexibility, background and PSF changes were tested. A fixed local template with amplitude learned from only one Euclid visit group reduced held-out cell MSE by 73% (early to late) and 66% (late to early) relative to the smooth model; this is a shape prediction, not a tidal model.
- At a reference contrast comparable to the prior coadd, 15 of 18 illustrative arc injections per group exceeded the strongest comparison-sector residual in each Euclid VIS and DECam *g* split. The two 2013 exposures each recovered six of six at reference contrast, but only two and three of six at half contrast. These are tests of the prepared images and our fitting, not end-to-end calibrations of upstream sky subtraction.
- Near-infrared checks at the locked geometry are supportive but do not count as independent surveys. We do not claim a decisive UV, infrared or gas counterpart. No usable stellar spectrum of the edge was identified; the MUSE study in the supplement is feasibility modelling only.

## Prior work and data credits

- [Sola et al. 2025, STRRINGS](https://doi.org/10.1093/mnras/staf1647): electronic Table 1 lists NGC 1567 with three stream, two shell, two tail and two no-feature votes. The table does not give a radius or PA for those classifications. Neither the absence of a matching name in the released stream-region list nor the absence of a published edge coordinate establishes priority. The companion also appears in Table 1. The accompanying provenance records the table and archive receipt.
- [Arp & Madore, AM 0419−482](https://ned.ipac.caltech.edu/level5/SPGA_Atlas/SPGA2b.html) and [Couto da Silva & de Souza 2006](https://doi.org/10.1051/0004-6361:20054442) document the pair. Their images and analyses provide context, not a resolved identification of the SE break.
- This work has made use of the Data Release (DR1) data from the Euclid mission of the European Space Agency (ESA). See [Euclid DR1-Foundation at IRSA](https://doi.org/10.26131/IRSA680), [release documentation](https://euclid.esac.esa.int/dr/dr1/expsup/master.html) and the [Euclid Archive Data Access Guide](https://irsa.ipac.caltech.edu/euclid-archive-documentation/data-access/).
- The optical cutout is credited **Legacy Surveys / D. Lang (Perimeter Institute)** under the [Legacy Surveys image terms](https://www.legacysurvey.org/acknowledgment/). The analyses use [DESI Legacy Imaging Surveys DR10](https://www.legacysurvey.org/dr10/description/) and public Blanco/DECam exposures through the [NSF NOIRLab Astro Data Archive](https://astroarchive.noirlab.edu/). Exposure and program identifiers are in provenance.

## Next discriminating observation

A deep optical integral-field pointing on the edge that measures stellar absorption on both sides would address a different question from imaging. The accompanying MUSE study favours treating a first pointing as a pilot; simulated separability depends on the unknown stellar light fraction, kinematic separation and actual sky residuals. No telescope time was requested.

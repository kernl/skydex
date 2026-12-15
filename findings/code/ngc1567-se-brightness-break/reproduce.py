"""Recompute the claim from archived masked cell values (Python 3 stdlib only).

This validates profile-level calculations, not the upstream instrument
calibration, pixel selection, astrometry, or source masks.
"""
import csv
import json
from collections import defaultdict
from math import isclose, sqrt
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parent
TOL = 1e-8


def read(name):
    with (ROOT / name).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def box(group, low, high, column):
    vals = [group[radius][column] for radius in sorted(group)
            if low <= radius < high and group[radius][column] is not None]
    return median(vals) if len(vals) >= 2 else None


def contrast(sectors, column):
    values = []
    for group in sectors.values():
        inner, middle, outer = [box(group, a, b, column)
                                for a, b in ((62, 70), (76, 84), (90, 98))]
        if None not in (inner, middle, outer):
            values.append(middle - (inner + outer) / 2)
    if len(values) < 5:
        raise ValueError(f"Only {len(values)} valid sectors")
    return median(values), len(values)


def max_drop(sectors):
    profiles = defaultdict(list)
    for sector in sectors.values():
        for r, (data, _, _) in sector.items():
            if data is not None:
                profiles[r].append(data)
    scores = []
    for r in range(73, 94, 2):
        if profiles[r - 2] and profiles[r + 2]:
            scores.append(((median(profiles[r - 2]) - median(profiles[r + 2])) / 4, r))
    return max(scores, key=lambda x: x[0])[1]


def verify(a, b, context):
    if not isclose(float(a), float(b), abs_tol=TOL, rel_tol=0):
        raise AssertionError(f"{context}: calculated {a}, table {b}")


def main():
    grouped = defaultdict(lambda: defaultdict(dict))
    for row in read("visit-cells.csv"):
        key = (row["group"], row["epoch"])
        v = float(row["data_nMgy_per_arcsec2"]) if row["data_nMgy_per_arcsec2"] else None
        m = float(row["smooth_model_nMgy_per_arcsec2"]) if row["smooth_model_nMgy_per_arcsec2"] else None
        grouped[key][int(row["pa_min_deg"])][int(row["radius_center_arcsec"])] = (
            v, m, v - m if v is not None and m is not None else None
        )
    eu, de = read("euclid-split.csv"), read("decam-split.csv")
    print("Data group      Split   Raw C     Model C   Residual C  Max control   N  Max drop")
    for group, source, tag in [
        ("Euclid VIS", eu, "epochs"), ("DECam g", de, "decam-g"), ("DECam r", de, "decam-r")
    ]:
        for epoch in ("early", "late"):
            sectors = grouped[group, epoch]
            c0, n = contrast(sectors, 0)
            c1, _ = contrast(sectors, 1)
            c2, _ = contrast(sectors, 2)
            drop = max_drop(sectors)
            rows = [r for r in source if r["group_pair"] == tag and r["epoch"] == epoch]
            target = next(r for r in rows if r["PA"] == "120")
            for v, col in [(c0, "C_data_approx_nM_per_arcsec2"), (c1, "C_H0_approx_nM_per_arcsec2"),
                           (c2, "C_residual_approx_nM_per_arcsec2"), (n, "valid_slices"),
                           (drop, "maxdrop_radius_as")]:
                verify(v, target[col], (group, epoch, col))
            controls = [float(r["C_residual_approx_nM_per_arcsec2"]) for r in rows if r["PA"] != "120"]
            maximum = max(controls)
            if epoch != "diff":
                assert c2 > maximum, (group, epoch, c2, maximum)
            print(f"{group:15s} {epoch:5s} {c0: .6f}  {c1: .6f}  {c2: .6f}   {maximum: .6f}"
                  f"   {n:1d}   {drop:2d} arcsec ({len(controls)} controls)")
    print("\n2013 exposures: diagnostic from the supplied image-measurement table")
    rows = read("delve-test.csv")
    inj = read("delve-injections.csv")
    provenance = json.loads((ROOT / "provenance.json").read_text())
    for item in provenance["decam_2013_individual_exposures"]:
        eid = str(item["expnum"])
        repeated = [r for r in rows if eid in r["candidate"] and r["dataset"] == "new"]
        assert not item["used_by_local_DR10_brick"]
        target = next(r for r in repeated if r["PA"] == "120")
        controls = [float(r["C_residual"]) for r in repeated if r["PA"] != "120"]
        assert len(controls) == 6 and float(target["C_residual"]) > max(controls)
        q = [r for r in inj if eid in r["candidate"]]
        counts = []
        for f in (1.0, 0.5):
            subset = [r for r in q if float(r["ref_multiplier"]) == f]
            passed = sum(float(r["injected"]) > float(r["strongest_control"]) for r in subset)
            assert all((float(r["injected"]) > float(r["strongest_control"])) ==
                       (r["above_max"].lower() == "true") for r in subset)
            counts.append(f"{passed}/{len(subset)}")
        print(f"{eid} {item['ccd']}: C_res={float(target['C_residual']):.5f}, "
              f"control max={max(controls):.5f}, drop={target['drop_radius_arcsec']} arcsec, "
              f"injections 1x={counts[0]}, 0.5x={counts[1]}")
    for epoch in ("epochs-early", "epochs-late", "decam-g-early", "decam-g-late"):
        samples = [r for r in read("injections.csv") if r["epoch"] == epoch
                   and float(r["amplitude_relative_to_prior"]) == 1]
        ok = sum(float(r["injected"]) > float(r["max_control"]) for r in samples)
        assert (ok, len(samples)) == (15, 18)
        print(f"{epoch}: reference injection rank check {ok}/{len(samples)}")
    shapes = read("shape.csv")
    late = {r["model"]: sqrt(float(r["M1_MSE"])) for r in shapes if r["data"] == "VIS late"}
    print(f"VIS late profile RMSE: projected fold {late['fold']:.6f}; smooth taper {late['taper']:.6f}")
    g = defaultdict(dict)
    for row in shapes:
        if row["data"].startswith("DECam g "):
            g[row["data"], row["split"]][row["model"]] = float(row["M1_MSE"])
    assert len(g) == 4 and all(v["taper"] < v["fold"] for v in g.values())
    print("PASS: profile-level checks; no physical classification or discovery significance inferred.")


if __name__ == "__main__":
    main()

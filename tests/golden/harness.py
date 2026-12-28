"""Golden outputs: every public method of cattle_lca on fixed input sets, written so they compare exactly.

Input sets are in ``tests/golden/inputs`` (``<name>_animals.csv``, plus an optional ``<name>_farms.csv``;
without one, ``EXAMPLE_FARM`` is used for each farm_id):

- ``example``: a small herd of 2018 (the README example until 0.4.0);
- ``national_2020``: grassland_production's national 2020 cattle herd (its test baseline, 6.83 M head).

For each set the harness records:

- ``totals.csv``: farm_id, class, method, value, for every collection-level method of
  ClimateChangeTotals, EutrophicationTotals, AirQualityTotals and Allocation, plus the farm-level
  fertiliser and upstream methods;
- ``cohorts.csv``: farm_id, cohort, class, method, value, for every per-animal method of the stage
  classes.

Numbers are written with ``repr()``. Expected files live in ``tests/golden/expected/<set>/``. They change
only in the commit of an approved change that alters results. Regenerate them with:

    .venv/bin/python tests/golden/harness.py
"""
import csv
import inspect
import os
import warnings

import pandas as pd

import cattle_lca.lca as L
from cattle_lca.resource_manager.cattle_lca_data_manager import LCADataManager
from cattle_lca.resource_manager.models import load_farm_data, load_livestock_data

HERE = os.path.dirname(os.path.abspath(__file__))
INPUTS = os.path.join(HERE, "inputs")
EXPECTED = os.path.join(HERE, "expected")

EF_COUNTRY = "ireland"
EXAMPLE_FARM = {
    "ef_country": "ireland", "year": 2018, "total_urea_kg": 2072487.127, "total_lime_kg": 2072487.127,
    "an_n_fert": 2072487.127, "urea_n_fert": 2072487, "total_urea_abated": 17310655.18,
    "urea_abated_n_fert": 17310655.18, "total_p_fert": 1615261.859, "total_k_fert": 3922778.8,
    "diesel_kg": 0, "elec_kwh": 0,
}
PER_ANIMAL = ["Energy", "GrassFeed", "GrazingStage", "HousingStage", "StorageStage", "DailySpread", "Upstream"]
COLLECTION = ["ClimateChangeTotals", "EutrophicationTotals", "AirQualityTotals", "Allocation"]
# ClimateChangeTotals methods that take one cohort, not a collection
CCT_PER_ANIMAL = {"Enteric_CH4", "PRP_Total", "Total_manure_ch4"}


def _public_methods(cls):
    return [(n, f) for n, f in inspect.getmembers(cls, inspect.isfunction) if not n.startswith("_")]


def _farm_args(farm, params):
    m = {
        "total_urea": farm.urea_n_fert, "total_urea_abated": farm.total_urea_abated, "total_n_fert": farm.an_n_fert,
        "total_lime": farm.total_lime_kg, "total_p_fert": farm.total_p_fert, "total_k_fert": farm.total_k_fert,
        "total_lime_fert": farm.total_lime_kg, "diesel_kg": farm.diesel_kg, "elec_kwh": farm.elec_kwh,
    }
    return {p: m[p] for p in params}


def read_inputs(path):
    """Read an input file with every number exactly as written.

    pandas 2's default parser rounds some 17-digit numbers in the last digit; pandas 3's does not, and warns about
    ``float_precision``.
    """
    options = {"float_precision": "round_trip"} if int(pd.__version__.split(".")[0]) < 3 else {}
    return pd.read_csv(path, index_col=0, **options)


def input_sets():
    return sorted(fn[: -len("_animals.csv")] for fn in os.listdir(INPUTS) if fn.endswith("_animals.csv"))


def compute(name):
    """Return (totals, cohorts) rows for one input set; values as repr() strings."""
    # every public method is recorded, so also the old names that still work and warn
    with warnings.catch_warnings():
        warnings.filterwarnings("ignore", message=".* is deprecated since cattle_lca", category=DeprecationWarning)
        return _compute(name)


def _compute(name):
    animals_df = read_inputs(os.path.join(INPUTS, f"{name}_animals.csv"))
    farms_path = os.path.join(INPUTS, f"{name}_farms.csv")
    if os.path.exists(farms_path):
        farms_df = read_inputs(farms_path)
    else:
        farms_df = pd.DataFrame([dict(EXAMPLE_FARM, farm_id=fid) for fid in sorted(animals_df.farm_id.unique())])

    animals = load_livestock_data(animals_df)
    farms = {f.farm_id: f for f in load_farm_data(farms_df).values()}
    cattle_cohorts = set(LCADataManager(EF_COUNTRY).cohorts_data)
    objs = {c: (getattr(L, c)(EF_COUNTRY) if c != "Allocation" else L.Allocation()) for c in PER_ANIMAL + COLLECTION}
    objs["FertiliserInputs"] = L.FertiliserInputs(EF_COUNTRY)

    totals, cohorts = [], []
    for farm_id in sorted(animals):
        coll = animals[farm_id]["animals"]
        farm = farms.get(farm_id)
        for cname in COLLECTION + ["FertiliserInputs", "Upstream"]:
            for mname, f in _public_methods(getattr(L, cname)):
                params = list(inspect.signature(f).parameters)[1:]
                if mname.startswith("create_") or (cname == "ClimateChangeTotals" and mname in CCT_PER_ANIMAL):
                    continue
                if params == ["animal"]:
                    if cname in ("FertiliserInputs", "Upstream"):
                        continue
                    val = getattr(objs[cname], mname)(coll)
                else:
                    if farm is None:
                        continue
                    val = getattr(objs[cname], mname)(**_farm_args(farm, params))
                totals.append([str(farm_id), cname, mname, repr(float(val))])
        for cohort in sorted(vars(coll)):
            if cohort not in cattle_cohorts:
                continue
            animal = getattr(coll, cohort)
            for cname in PER_ANIMAL + ["ClimateChangeTotals"]:
                for mname, f in _public_methods(getattr(L, cname)):
                    if cname == "ClimateChangeTotals" and mname not in CCT_PER_ANIMAL:
                        continue
                    params = list(inspect.signature(f).parameters)[1:]
                    if params == ["animal"]:
                        args = (animal,)
                    elif params == ["animal", "share_in_percent"]:
                        args = (animal, 10.0)
                    else:
                        continue
                    val = getattr(objs[cname], mname)(*args)
                    cohorts.append([str(farm_id), cohort, cname, mname, repr(float(val))])
    return totals, cohorts


def read_expected(name):
    def rows(fn):
        with open(os.path.join(EXPECTED, name, fn), newline="") as fh:
            return list(csv.reader(fh))[1:]
    return rows("totals.csv"), rows("cohorts.csv")


def write_expected(name):
    totals, cohorts = compute(name)
    out = os.path.join(EXPECTED, name)
    os.makedirs(out, exist_ok=True)
    for fn, header, data in (("totals.csv", ["farm_id", "class", "method", "value"], totals),
                             ("cohorts.csv", ["farm_id", "cohort", "class", "method", "value"], cohorts)):
        with open(os.path.join(out, fn), "w", newline="") as fh:
            w = csv.writer(fh, lineterminator="\n")
            w.writerow(header)
            w.writerows(data)
    print(f"{name}: {len(totals)} totals, {len(cohorts)} cohort values")


if __name__ == "__main__":
    for set_name in input_sets():
        write_expected(set_name)

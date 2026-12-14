"""Extract the EF 3.1 characterisation factors cattle_lca uses into ``data_sources/characterisation_factors_ef31.csv``.

Source: the European Commission (JRC) Environmental Footprint reference package 3.1, ILCD format, as downloaded from
the EPLCA platform. The package is not copied into this repository; pass the path of its ``ILCD`` folder:

    .venv/bin/python tools/extract_ef31.py "<.goblin-context>/data/JRC/EF-v3.1 (4)/ILCD"

For each factor below, the Irish value is taken where EF 3.1 gives one (``<location>IE</location>``); otherwise the
method's default (no location). The emissions cattle_lca reports:
- ammonia to air (kg NH3; the package's NH3-N x 17/14);
- nitrogen leached to water (kg N; EF 3.1 flow "nitrogen, total (excluding N2)");
- phosphorus leached to water (kg P; EF 3.1 flow "phosphorus, total").
Then run ``tools/build_database.py``.
"""
import csv
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data_sources", "characterisation_factors_ef31.csv")

# (EF 3.1 method name, category in cattle_lca, EF 3.1 flow description, flow, compartment, flow unit)
WANTED = [
    ("Eutrophication, freshwater", "eutrophication_freshwater", "phosphorus, total(Mass,kg,Emissions to water, unspecified)",
     "phosphorus", "water", "kg P"),
    ("Eutrophication marine", "eutrophication_marine", "ammonia(Mass,kg,Emissions to air, unspecified)",
     "ammonia", "air", "kg NH3"),
    ("Eutrophication marine", "eutrophication_marine", "nitrogen, total (excluding N2)(Mass,kg,Emissions to water, unspecified)",
     "nitrogen", "water", "kg N"),
    ("Eutrophication, terrestrial", "eutrophication_terrestrial", "ammonia(Mass,kg,Emissions to air, unspecified)",
     "ammonia", "air", "kg NH3"),
]
UNITS = {"kg P equivalents": "kg P eq", "kg N equivalents": "kg N eq", "mol N equivalents": "mol N eq"}


def read_methods(ilcd):
    """EF 3.1 method name -> (file name, unit, {(flow description, location): value})."""
    methods = {}
    for path in sorted(glob.glob(os.path.join(ilcd, "lciamethods", "*.xml"))):
        with open(path, encoding="utf-8") as fh:
            x = fh.read()
        name = re.search(r"<common:name[^>]*>([^<]*)", x).group(1)
        unit = re.search(r"referenceQuantity.*?<common:shortDescription[^>]*>([^<]*)", x, re.S).group(1)
        factors = {}
        for m in re.finditer(r"<factor>(.*?)</factor>", x, re.S):
            b = m.group(1)
            d = re.search(r"<common:shortDescription[^>]*>([^<]*)", b)
            loc = re.search(r"<location>([^<]*)", b)
            factors[(d.group(1).strip() if d else "", loc.group(1) if loc else "")] = \
                float(re.search(r"<meanValue>([^<]*)", b).group(1))
        methods[name] = (os.path.basename(path), unit, factors)
    return methods


def main(ilcd):
    methods = read_methods(ilcd)
    rows = []
    for method, category, flow_desc, flow, compartment, flow_unit in WANTED:
        fname, unit, factors = methods[method]
        if (flow_desc, "IE") in factors:
            location, value = "IE", factors[(flow_desc, "IE")]
        elif (flow_desc, "") in factors:
            location, value = "default", factors[(flow_desc, "")]
        else:
            raise KeyError(f"{method}: no factor for {flow_desc}")
        rows.append({"method": "EF 3.1", "category": category, "flow": flow, "compartment": compartment,
                     "location": location, "unit": f"{UNITS[unit]} ({flow_unit})-1", "value": repr(value),
                     "status": "literature", "source_id": "jrc_ef31",
                     "reference": f"EF 3.1 ILCD lciamethods/{fname} ({method})",
                     "note": f"EF 3.1 flow: {flow_desc}"})
    with open(OUT, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(f"wrote {os.path.relpath(OUT, ROOT)}: {len(rows)} factors")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])

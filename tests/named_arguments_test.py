"""Methods that take several amounts of fertiliser, lime, fuel or electricity accept them by name only.

Three plain numbers in the wrong order gave a wrong result and no error: with 40,000 kg urea N, 10,000 kg protected
urea N and 50,000 kg other N, swapping the first two changes direct N2O from 1320.0 to 1390.7 kg.
"""
import inspect
import os
import unittest

import cattle_lca.lca as L
from cattle_lca.resource_manager.cattle_lca_data_manager import LCADataManager
from cattle_lca.resource_manager.models import load_livestock_data
from golden.harness import INPUTS, read_inputs

AMOUNTS = {"total_urea", "total_urea_abated", "total_n_fert", "total_p_fert", "total_k_fert", "total_lime",
           "total_lime_fert", "diesel_kg", "elec_kwh"}
CLASSES = ("FertiliserInputs", "Upstream", "ClimateChangeTotals", "EutrophicationTotals", "AirQualityTotals")


def methods_with_several_amounts():
    for cname in CLASSES:
        for mname, f in inspect.getmembers(getattr(L, cname), inspect.isfunction):
            params = [p for p in inspect.signature(f).parameters.values() if p.name in AMOUNTS]
            if len(params) > 1:
                yield cname, mname, params


class NamedArgumentsTestCase(unittest.TestCase):
    def test_every_method_with_several_amounts_takes_them_by_name_only(self):
        found = list(methods_with_several_amounts())
        self.assertGreaterEqual(len(found), 20)
        for cname, mname, params in found:
            for p in params:
                self.assertIs(p.kind, p.KEYWORD_ONLY, f"{cname}.{mname}: {p.name}")

    def test_amounts_without_names_are_refused(self):
        with self.assertRaises(TypeError):
            L.ClimateChangeTotals("ireland").N2O_direct_fertiliser(40000.0, 10000.0, 50000.0)

    def test_worked_case(self):
        n2o = L.ClimateChangeTotals("ireland").N2O_direct_fertiliser
        self.assertAlmostEqual(n2o(total_urea=40000.0, total_urea_abated=10000.0, total_n_fert=50000.0), 1320.0, places=1)
        self.assertAlmostEqual(n2o(total_n_fert=50000.0, total_urea_abated=10000.0, total_urea=40000.0), 1320.0, places=1)


class SheepInTheHerdTestCase(unittest.TestCase):
    """goblin_lite passes cattle and sheep together: the sheep must not change the cattle results."""

    def test_same_results_with_and_without_sheep(self):
        herd = read_inputs(os.path.join(INPUTS, "national_2020_animals.csv"))
        cattle = herd[herd.cohort.isin(LCADataManager("ireland").cohorts_data)]
        self.assertLess(len(cattle), len(herd), "the input set should hold sheep")
        mixed, alone = (next(iter(load_livestock_data(d).values()))["animals"] for d in (herd, cattle))
        for cname in ("ClimateChangeTotals", "EutrophicationTotals", "AirQualityTotals"):
            totals = getattr(L, cname)("ireland")
            for mname, f in inspect.getmembers(getattr(L, cname), inspect.isfunction):
                if (list(inspect.signature(f).parameters) != ["self", "animal"] or mname.startswith("_")
                        or mname in ("Enteric_CH4", "PRP_Total", "Total_manure_ch4")):   # these take one cohort
                    continue
                self.assertEqual(getattr(totals, mname)(mixed), getattr(totals, mname)(alone), f"{cname}.{mname}")


if __name__ == "__main__":
    unittest.main()

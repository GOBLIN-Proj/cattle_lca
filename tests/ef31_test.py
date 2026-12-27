"""Eutrophication by the JRC Environmental Footprint 3.1 method, alongside CML (owner, 2026-12-14).

EF 3.1 does not give one phosphate total. It scores three separate questions, in their own units (never added):
    freshwater (kg P eq):   P leached x 1.0                                   (rivers and lakes are short of P)
    marine (kg N eq):       NH3 x 0.092 (Ireland) + N leached x 1.0           (estuaries and sea are short of N)
    terrestrial (mol N eq): NH3 x 1.085 (Ireland)                             (ammonia settling on land habitats)
NH3 = NH3-N x 17/14. The raw emissions are the same as for CML (AirQualityTotals NH3-N; EutrophicationTotals
*_N_leach, *_P_leach). Weights: table characterisation_factors_ef31, written by tools/extract_ef31.py from the JRC
EF 3.1 reference package. Values are written out on purpose.
"""
import math
import os
import sqlite3
import unittest


from cattle_lca.database import DATABASE_FILE, get_local_dir
from cattle_lca.lca import AirQualityTotals, EutrophicationTotals
from cattle_lca.resource_manager.models import load_livestock_data
from golden.harness import read_inputs

INPUTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "golden", "inputs", "national_2020_animals.csv")
NH3_N_TO_NH3 = 17 / 14
FRESHWATER_P = 1.0          # kg P eq per kg P to water (EF 3.1 default)
MARINE_NH3 = 0.092          # kg N eq per kg NH3 to air (EF 3.1, Ireland)
MARINE_N = 1.0              # kg N eq per kg N to water (EF 3.1 default)
TERRESTRIAL_NH3 = 1.085     # mol N eq per kg NH3 to air (EF 3.1, Ireland)
UREA, UREA_ABATED, N_FERT, P_FERT = 1000.0, 400.0, 2500.0, 300.0


class EF31TestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        df = read_inputs(INPUTS)
        cls.herd = list(load_livestock_data(df).values())[0]["animals"]
        cls.ep, cls.aq = EutrophicationTotals("ireland"), AirQualityTotals("ireland")

    def assertClose(self, a, b):
        self.assertTrue(math.isclose(a, b, rel_tol=1e-12, abs_tol=1e-9), f"{a} != {b}")

    def test_manure(self):
        nh3 = self.aq.total_manure_NH3_AQ(self.herd) * NH3_N_TO_NH3
        self.assertClose(self.ep.total_manure_eutrophication_marine_ef31(self.herd), nh3 * MARINE_NH3)
        self.assertClose(self.ep.total_manure_eutrophication_terrestrial_ef31(self.herd), nh3 * TERRESTRIAL_NH3)

    def test_grazing_soils(self):
        h = self.herd
        nh3 = self.aq.total_grazing_soils_NH3_AQ(h) * NH3_N_TO_NH3
        self.assertClose(self.ep.total_grazing_soils_eutrophication_freshwater_ef31(h),
                         self.ep.total_grazing_soils_P_leach(h) * FRESHWATER_P)
        self.assertClose(self.ep.total_grazing_soils_eutrophication_marine_ef31(h),
                         nh3 * MARINE_NH3 + self.ep.total_grazing_soils_N_leach(h) * MARINE_N)
        self.assertClose(self.ep.total_grazing_soils_eutrophication_terrestrial_ef31(h), nh3 * TERRESTRIAL_NH3)

    def test_fertiliser_soils(self):
        nh3 = self.aq.total_fertiliser_soils_NH3_AQ(total_urea=UREA, total_urea_abated=UREA_ABATED, total_n_fert=N_FERT) * NH3_N_TO_NH3
        self.assertClose(self.ep.total_fertiliser_soils_eutrophication_freshwater_ef31(total_urea=UREA, total_urea_abated=UREA_ABATED, total_n_fert=N_FERT, total_p_fert=P_FERT),
                         self.ep.total_fertiliser_soils_P_leach(total_urea=UREA, total_urea_abated=UREA_ABATED, total_n_fert=N_FERT, total_p_fert=P_FERT) * FRESHWATER_P)
        self.assertClose(self.ep.total_fertiliser_soils_eutrophication_marine_ef31(total_urea=UREA, total_urea_abated=UREA_ABATED, total_n_fert=N_FERT),
                         nh3 * MARINE_NH3 + self.ep.total_fertiliser_soils_N_leach(total_urea=UREA, total_urea_abated=UREA_ABATED, total_n_fert=N_FERT) * MARINE_N)
        self.assertClose(self.ep.total_fertiliser_soils_eutrophication_terrestrial_ef31(total_urea=UREA, total_urea_abated=UREA_ABATED, total_n_fert=N_FERT),
                         nh3 * TERRESTRIAL_NH3)

    def test_national_2020_cattle(self):
        """Freshwater 1.69 kt P eq, marine 46.5 kt N eq, terrestrial 99.2 million mol N eq (46.48 and 99.26 before dossier F36; 46.47 and 99.24 before F34; 46.29 and 98.11
        on a covered tank, before the herd took the national average store; 46.32 and 98.16 before dossier W2; 48.7 and 103.5 before dossier C9; 49.0 and 104.3 before F28; 49.6 and 105.5 before G2). Freshwater was 4.39 with P as
        N x 1.8/5 (P2O5 used as P); marine and terrestrial were 47.96 and 101.85 with concentrate protein at 13.8% for all
        cattle (dossier A2)."""
        h = self.herd
        self.assertAlmostEqual(self.ep.total_grazing_soils_eutrophication_freshwater_ef31(h) / 1e6, 1.685, places=3)
        marine = self.ep.total_manure_eutrophication_marine_ef31(h) + self.ep.total_grazing_soils_eutrophication_marine_ef31(h)
        self.assertAlmostEqual(marine / 1e6, 46.46, places=2)
        terrestrial = (self.ep.total_manure_eutrophication_terrestrial_ef31(h)
                       + self.ep.total_grazing_soils_eutrophication_terrestrial_ef31(h))
        self.assertAlmostEqual(terrestrial / 1e6, 99.23, places=2)


class EF31TableTestCase(unittest.TestCase):
    def test_values_and_source(self):
        con = sqlite3.connect(os.path.join(get_local_dir(), DATABASE_FILE))
        try:
            rows = {(c, f, comp): (v, loc, st, src) for c, f, comp, v, loc, st, src in con.execute(
                "SELECT category, flow, compartment, value, location, status, source_id FROM characterisation_factors_ef31")}
        finally:
            con.close()
        self.assertEqual(rows[("eutrophication_freshwater", "phosphorus", "water")][:2], (FRESHWATER_P, "default"))
        self.assertEqual(rows[("eutrophication_marine", "ammonia", "air")][:2], (MARINE_NH3, "IE"))
        self.assertEqual(rows[("eutrophication_marine", "nitrogen", "water")][:2], (MARINE_N, "default"))
        self.assertEqual(rows[("eutrophication_terrestrial", "ammonia", "air")][:2], (TERRESTRIAL_NH3, "IE"))
        for key, (_, _, status, source) in rows.items():
            with self.subTest(factor=key):
                self.assertEqual((status, source), ("literature", "jrc_ef31"))


if __name__ == "__main__":
    unittest.main()

"""N excretion follows the NID 2026 method (Annex 3.3.E, Eq 10.31-10.33): Nex = N intake - N retained, per cohort.

N intake   = GE x 365 / 18.8 x CP% / 100 / 6.25 (concentrate and grass each with their own GE and CP)
N retained = 365 x [milk kg x milk protein% / 100 / 6.38 + WG x (268 - 7.03 x NEg / WG) / 1000 / 6.25]

The NID numbers are written out here on purpose, so a change to the database values fails this test.
"""
import math
import os
import sqlite3
import unittest

import pandas as pd

from cattle_lca.database import DATABASE_FILE, get_local_dir
from cattle_lca.lca import Energy, GrazingStage, HousingStage
from cattle_lca.resource_manager.models import load_livestock_data

DAIRY_CONCENTRATE = {"dairy_cows", "DxD_heifers_less_2_yr", "DxD_heifers_more_2_yr", "DxD_calves_f"}


def concentrate_protein(animal):
    """Concentrate protein, % of dry matter: dairy 18.9, beef 17.8 (concentrate_protein_test; owner 2026-12-18; on 0.85
    dry matter since dossier G2, 2026-12-19)."""
    return 18.9 if animal.cohort in DAIRY_CONCENTRATE else 17.8

INPUTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "golden", "inputs", "national_2020_animals.csv")
COHORTS = ["dairy_cows", "DxD_steers_less_2_yr", "bulls"]

GE_PER_KG_DM = 18.8            # NID 2026 Eq 10.32
PROTEIN_TO_N = 6.25            # NID 2026 Eq 10.32 / 10.33
GRAZED_GRASS_PROTEIN, AVERAGE_SILAGE_PROTEIN = 18.0, 12.0  # % of dry matter, Teagasc; forage outdoors and indoors
MILK_PROTEIN_TO_N = 6.38       # NID 2026 Eq 10.33
GAIN_A, GAIN_B = 268.0, 7.03   # NID 2026 Eq 10.33 (NRC 1996 Eq 3-8)
MILK_PROTEIN_2020 = 3.551998071359691  # %, NIR 2024 Annex 3.3 Table 3.3.J(ii), 2020
MILK_DENSITY = 1.033           # kg/l, as the package


def _herd(milk_protein=None):
    df = pd.read_csv(INPUTS, index_col=0, float_precision="round_trip")
    df = df[df.cohort.isin(COHORTS)].copy()
    if milk_protein is not None:
        df["milk_protein"] = milk_protein
    return list(load_livestock_data(df).values())[0]["animals"]


def _expected(animal, milk_protein_pct):
    e = Energy("ireland")
    dm = e.data_manager_class
    cp_c = concentrate_protein(animal)
    indoors = (animal.t_indoors + animal.t_stabled) / 24
    cp_g = GRAZED_GRASS_PROTEIN * (1 - indoors) + AVERAGE_SILAGE_PROTEIN * indoors
    ge_c = e.gross_energy_from_concentrate(animal)
    ge_g = e.gross_energy_from_grass(animal)
    n_intake = (ge_c * 365 / GE_PER_KG_DM) * (cp_c / 100 / PROTEIN_TO_N) + \
               (ge_g * 365 / GE_PER_KG_DM) * (cp_g / 100 / PROTEIN_TO_N)
    n_milk = animal.daily_milk * MILK_DENSITY * milk_protein_pct / 100 / MILK_PROTEIN_TO_N
    wg = dm.get_cohort_parameter(animal.cohort, "weight_gain")()
    n_gain = 0.0
    if wg > 0:
        n_gain = wg * (GAIN_A - GAIN_B * e.net_energy_for_weight_gain(animal) / wg) / 1000 / PROTEIN_TO_N
    return n_intake, (n_milk + n_gain) * 365


class NExcretionTestCase(unittest.TestCase):
    def assertClose(self, a, b, msg=None):
        self.assertTrue(math.isclose(a, b, rel_tol=1e-12, abs_tol=1e-12), f"{a} != {b} {msg or ''}")

    def test_nex_is_intake_minus_retained_per_cohort(self):
        herd = _herd()
        grazing, housing, energy = GrazingStage("ireland"), HousingStage("ireland"), Energy("ireland")
        for cohort in COHORTS:
            a = getattr(herd, cohort)
            n_intake, n_retained = _expected(a, MILK_PROTEIN_2020)
            with self.subTest(cohort=cohort):
                self.assertClose(energy.n_intake_per_year(a), n_intake, cohort)
                self.assertClose(energy.n_retention_per_year(a), n_retained, cohort)
                self.assertClose(energy.n_excretion_per_year(a), n_intake - n_retained, cohort)
                split = grazing.net_excretion_GRAZING(a) + housing.net_excretion_HOUSED(a)
                self.assertClose(split, (n_intake - n_retained) * (a.t_outdoors + a.t_indoors) / 24, cohort)

    def test_dairy_cow_retains_milk_n_only(self):
        a = _herd().dairy_cows
        n_milk = a.daily_milk * MILK_DENSITY * MILK_PROTEIN_2020 / 100 / MILK_PROTEIN_TO_N * 365
        self.assertClose(Energy("ireland").n_retention_per_year(a), n_milk)

    def test_bulls_with_no_gain_or_milk_retain_nothing(self):
        a = _herd().bulls
        e = Energy("ireland")
        self.assertEqual(e.n_retention_per_year(a), 0.0)
        self.assertClose(e.n_excretion_per_year(a), e.n_intake_per_year(a))

    def test_milk_protein_input_is_used_when_given(self):
        a = _herd(milk_protein=4.0).dairy_cows
        _, n_retained = _expected(a, 4.0)
        self.assertClose(Energy("ireland").n_retention_per_year(a), n_retained)

    def test_blank_milk_protein_uses_the_database_default(self):
        blank = _herd(milk_protein=float("nan")).dairy_cows
        missing = _herd().dairy_cows
        e = Energy("ireland")
        self.assertEqual(e.n_retention_per_year(blank), e.n_retention_per_year(missing))


class NExcretionDatabaseTestCase(unittest.TestCase):
    def setUp(self):
        self.con = sqlite3.connect(os.path.join(get_local_dir(), DATABASE_FILE))

    def tearDown(self):
        self.con.close()

    def test_fixed_retention_fractions_are_gone(self):
        cols = [r[1] for r in self.con.execute('PRAGMA table_info("animal_features_database")')]
        self.assertFalse([c for c in cols if c.endswith("_n_retention")])

    def test_nid_factors_are_in_the_database_with_sources(self):
        expected = {
            ("emissions_factors_database", "ef_nex_gross_energy_per_kg_dm"): (GE_PER_KG_DM, "nid2026"),
            ("emissions_factors_database", "ef_nex_protein_to_n"): (PROTEIN_TO_N, "nid2026"),
            ("emissions_factors_database", "ef_nex_milk_protein_to_n"): (MILK_PROTEIN_TO_N, "nid2026"),
            ("emissions_factors_database", "ef_nex_gain_protein_intercept"): (GAIN_A, "nid2026"),
            ("emissions_factors_database", "ef_nex_gain_protein_neg_slope"): (GAIN_B, "nid2026"),
            ("animal_features_database", "milk_protein_percent_dairy_cows"): (MILK_PROTEIN_2020, "nir2024_annex33"),
        }
        for (table, col), (value, source) in expected.items():
            with self.subTest(column=col):
                got = self.con.execute(f'SELECT "{col}" FROM "{table}" WHERE ef_country="ireland"').fetchone()[0]
                self.assertEqual(got, value)
                status, src = self.con.execute(
                    "SELECT status, source_id FROM column_metadata WHERE table_name=? AND column_name=?",
                    (table, col)).fetchone()
                self.assertEqual((status, src), ("inventory", source))


if __name__ == "__main__":
    unittest.main()

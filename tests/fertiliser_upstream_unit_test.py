"""Fertiliser P and K are kg of elemental P and K; the upstream footprint converts them to P2O5 and K2O (dossier Q7b).

Making phosphate fertiliser (triple superphosphate) and potash (potassium chloride) has a footprint that the database
gives per kg P2O5 and per kg K2O (upstream.csv, Farm LCA REFS!K6, K7). Irish fertiliser statistics (CSO, from DAFM),
Teagasc and the Nitrates Regulations give elemental P and K, as does the Farm LCA workbook, which converts for the
footprint only (Farm!AL4: P x 142/62, K x 94/78). Until 0.4.0 the package read total_p_fert as P for leaching but as
P2O5 for the footprint, and total_k_fert as K2O.

Worked case: 1,000 kg P is 2,291 kg P2O5, x 2.02 = 4,628 kg CO2e (was 2,020); 1,000 kg K is 1,205 kg K2O,
x 0.495 = 596 kg CO2e (was 495). P lost to water stays 30 kg P.
"""
import math
import unittest

from cattle_lca.lca import EutrophicationTotals, FertiliserInputs, Upstream
from cattle_lca.resource_manager import units

# Teagasc Fertiliser Use Survey 2005-2015 (Dillon et al. 2018), appendix: P to P2O5 x 2.291, K to K2O x 1.205
TEAGASC_P_TO_P2O5, TEAGASC_K_TO_K2O = 2.291, 1.205
TSP_CO2E, TSP_PO4E = 2.02, 0.0453    # per kg P2O5, upstream.csv triple_superphosphate
KCL_CO2E, KCL_PO4E = 0.495, 0.000766  # per kg K2O, upstream.csv potassium_chloride


class FertiliserUpstreamUnitTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.up = Upstream("ireland")
        cls.ep = EutrophicationTotals("ireland")
        cls.fert = FertiliserInputs("ireland")

    def assertClose(self, a, b, rel=1e-12):
        self.assertTrue(math.isclose(a, b, rel_tol=rel, abs_tol=1e-9), f"{a} != {b}")

    def test_conversions(self):
        self.assertAlmostEqual(units.P_TO_P2O5, TEAGASC_P_TO_P2O5, places=3)
        self.assertAlmostEqual(units.K_TO_K2O, TEAGASC_K_TO_K2O, places=3)

    def test_worked_case(self):
        p_only = self.up.fert_upstream_CO2(total_n_fert=0.0, total_urea=0.0, total_urea_abated=0.0, total_p_fert=1000.0, total_k_fert=0.0, total_lime_fert=0.0)
        k_only = self.up.fert_upstream_CO2(total_n_fert=0.0, total_urea=0.0, total_urea_abated=0.0, total_p_fert=0.0, total_k_fert=1000.0, total_lime_fert=0.0)
        self.assertEqual(round(p_only), 4628)
        self.assertEqual(round(k_only), 596)

    def test_parts(self):
        up = self.up
        n, u, ua, p, k, lime = 2500.0, 1000.0, 400.0, 300.0, 700.0, 5000.0
        dm = up.data_manager_class
        co2 = (n * dm.get_upstream_AN_fertiliser_co2e() + (u + ua) * dm.get_upstream_urea_fertiliser_co2e()
               + p * units.P_TO_P2O5 * TSP_CO2E + k * units.K_TO_K2O * KCL_CO2E + lime * dm.get_upstream_lime_co2e())
        po4 = (n * dm.get_upstream_AN_fertiliser_po4e() + (u + ua) * dm.get_upstream_urea_fertiliser_po4e()
               + p * units.P_TO_P2O5 * TSP_PO4E + k * units.K_TO_K2O * KCL_PO4E + lime * dm.get_upstream_lime_po4e())
        self.assertClose(up.fert_upstream_CO2(total_n_fert=n, total_urea=u, total_urea_abated=ua, total_p_fert=p, total_k_fert=k, total_lime_fert=lime), co2)
        self.assertClose(up.fert_upstream_EP(total_n_fert=n, total_urea=u, total_urea_abated=ua, total_p_fert=p, total_k_fert=k, total_lime_fert=lime), po4)

    def test_leaching_reads_p(self):
        self.assertClose(self.ep.total_fertiliser_soils_P_leach(total_urea=0.0, total_urea_abated=0.0, total_n_fert=0.0, total_p_fert=1000.0), 30.0)


if __name__ == "__main__":
    unittest.main()

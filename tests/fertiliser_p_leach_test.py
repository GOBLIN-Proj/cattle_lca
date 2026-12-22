"""Phosphorus lost to water from fertiliser: fertiliser P only (dossier Q7).

Phosphorus reaches water from fertiliser P (superphosphate, the P in compound NPK and PK products) washed off or
drained from the field: kg P leached = total_p_fert x Frac_P_Leach (0.03, Farm LCA workbook REFS!B47, read only by
Farm!O4 on fertiliser P). Urea and CAN contain no phosphorus. The P in compound fertilisers, whose N is in the
non-urea N, is already in total_p_fert.

Until 0.4.0 the package also multiplied urea N and non-urea N by 0.03 and added them as "P": 100 kg N of urea and
10 kg P gave 3.3 kg P leached instead of 0.3 kg. urea_P_leach and n_fertiliser_P_leach now return 0 and warn; they
go in the release after 0.4.x.
"""
import math
import unittest
import warnings

from cattle_lca.lca import EutrophicationTotals, FertiliserInputs

FRAC_P_LEACH = 0.03   # kg P (kg P)-1, Farm LCA workbook REFS!B47
EP_P = 3.06           # kg PO4e (kg P)-1, CML


class FertiliserPLeachTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ep = EutrophicationTotals("ireland")
        cls.fert = FertiliserInputs("ireland")

    def assertClose(self, a, b):
        self.assertTrue(math.isclose(a, b, rel_tol=1e-12, abs_tol=1e-12), f"{a} != {b}")

    def test_worked_case(self):
        # 100 kg N as urea and 10 kg P: 0.3 kg P leached, 0.918 kg PO4e (was 3.3 kg P, 10.1 kg PO4e)
        self.assertClose(self.ep.total_fertiliser_soils_P_leach(100.0, 0.0, 0.0, 10.0), 0.3)
        self.assertClose(self.ep.fertiliser_soils_P_LEACH_PO4e_cml(100.0, 0.0, 0.0, 10.0), 0.3 * EP_P)

    def test_nitrogen_gives_no_p(self):
        for urea, abated, an in ((1000.0, 0.0, 0.0), (0.0, 400.0, 0.0), (0.0, 0.0, 2500.0), (1000.0, 400.0, 2500.0)):
            self.assertEqual(self.ep.total_fertiliser_soils_P_leach(urea, abated, an, 0.0), 0.0)

    def test_p_only(self):
        for urea, abated, an, p in ((0.0, 0.0, 0.0, 300.0), (1000.0, 400.0, 2500.0, 300.0), (5e6, 1e6, 3e7, 4e5)):
            self.assertClose(self.ep.total_fertiliser_soils_P_leach(urea, abated, an, p), p * FRAC_P_LEACH)
            self.assertClose(self.fert.p_fertiliser_P_leach(p), p * FRAC_P_LEACH)

    def test_old_methods_warn_and_return_zero(self):
        for name, args in (("urea_P_leach", (1000.0, 400.0)), ("n_fertiliser_P_leach", (2500.0,))):
            with warnings.catch_warnings(record=True) as caught:
                warnings.simplefilter("always")
                self.assertEqual(getattr(self.fert, name)(*args), 0.0)
            self.assertTrue(any(issubclass(w.category, DeprecationWarning) and name in str(w.message)
                                for w in caught), name)

    def test_total_does_not_warn(self):
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("always")
            self.ep.total_fertiliser_soils_P_leach(1000.0, 400.0, 2500.0, 300.0)
            self.ep.total_fertiliser_soils_PO4e_cml(1000.0, 400.0, 2500.0, 300.0)
        self.assertEqual([w for w in caught if issubclass(w.category, DeprecationWarning)], [])


if __name__ == "__main__":
    unittest.main()

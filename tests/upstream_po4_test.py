"""The upstream eutrophication total adds PO4e only, and electricity has the European market footprint (dossier C5).

Until 0.4.0 EutrophicationTotals.upstream_and_inputs_and_fuel_po4 added the CO2e of electricity and of making
fertiliser to the PO4e of diesel. The Farm LCA workbook adds three PO4e figures (TOTAL!S4 = Farm!AL4 + AA4 + V4).

Worked case: 1,000 kg N of CAN is 1,000 x 0.00678 = 6.78 kg PO4e (was 6,100, its CO2e). 1,000 kWh of electricity is
1.154 kg PO4e and 354.8 kg CO2e (REFS!L16:P16, ecoinvent 3.9, RER market average; were 0.0396 and 10.28).
"""
import math
import unittest

from cattle_lca.lca import ClimateChangeTotals, EutrophicationTotals, Upstream

# Farm LCA workbook REFS!L16:P16, "Electricity consumed (RER market average Ecoinvent 3.9)", per kWh
ELEC_CO2E, ELEC_PO4E, ELEC_SO2E = 0.354798906006672, 0.00115403566754041, 0.00172324332918021
ELEC_MJ, ELEC_SB = 8.53097128317895, 4.29671963713349e-06
CAN_PO4E = 0.00678                 # per kg N, REFS!M3
DIESEL_PO4E = 0.00089              # per kg, REFS!M15 (indirect; direct is 0, REFS!M49)

DIESEL, KWH = 3320.0, 7818.0       # kg, kWh
FERT = dict(total_n_fert=2500.0, total_urea=1000.0, total_urea_abated=400.0, total_p_fert=300.0, total_k_fert=700.0,
            total_lime_fert=5000.0)  # kg: CAN N, urea N, protected urea N, P, K, lime
NONE = dict.fromkeys(FERT, 0.0)


class UpstreamPO4TestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.up = Upstream("ireland")
        cls.ep = EutrophicationTotals("ireland")
        cls.cc = ClimateChangeTotals("ireland")

    def assertClose(self, a, b, rel=1e-12):
        self.assertTrue(math.isclose(a, b, rel_tol=rel, abs_tol=1e-12), f"{a} != {b}")

    def test_worked_case(self):
        total = self.ep.upstream_and_inputs_and_fuel_po4
        self.assertClose(total(diesel_kg=0.0, elec_kwh=0.0, **dict(NONE, total_n_fert=1000.0)), 1000 * CAN_PO4E)
        self.assertClose(total(diesel_kg=0.0, elec_kwh=1000.0, **NONE), 1000 * ELEC_PO4E)
        self.assertClose(total(diesel_kg=1000.0, elec_kwh=0.0, **NONE), 1000 * DIESEL_PO4E)

    def test_total_is_the_sum_of_the_po4e_parts(self):
        parts = self.up.diesel_PO4(DIESEL) + self.up.elec_PO4(KWH) + self.up.fert_upstream_EP(**FERT)
        self.assertClose(self.ep.upstream_and_inputs_and_fuel_po4(diesel_kg=DIESEL, elec_kwh=KWH, **FERT), parts)

    def test_co2_total_is_the_sum_of_the_co2e_parts(self):
        parts = self.up.diesel_CO2(DIESEL) + self.up.elec_CO2(KWH) + self.up.fert_upstream_CO2(**FERT)
        self.assertClose(self.cc.upstream_and_inputs_and_fuel_co2(diesel_kg=DIESEL, elec_kwh=KWH, **FERT), parts)

    def test_electricity_row_is_the_workbook_row(self):
        row = self.up.data_manager_class.loader_class.upstream.data_frame.set_index("upstream_type").loc["electricity_consumed"]
        for column, value in (("upstream_kg_co2e", ELEC_CO2E), ("upstream_kg_po4e", ELEC_PO4E),
                              ("upstream_kg_so2e", ELEC_SO2E), ("upstream_mje", ELEC_MJ),
                              ("upstream_kg_sbe", ELEC_SB)):
            self.assertClose(float(row[column]), value)
        self.assertClose(self.up.elec_CO2(1000.0), 1000 * ELEC_CO2E)
        self.assertClose(self.up.elec_PO4(1000.0), 1000 * ELEC_PO4E)


if __name__ == "__main__":
    unittest.main()

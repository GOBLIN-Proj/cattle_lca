BEGIN TRANSACTION;
CREATE TABLE "animal_features_database" (
	"ef_country"	TEXT,
	"birth_weight"	REAL,
	"mature_weight_bulls"	REAL,
	"mature_weight_dairy_cows"	REAL,
	"mature_weight_suckler_cows"	REAL,
	"dairy_cows_weight_gain"	REAL,
	"suckler_cows_weight_gain"	REAL,
	"DxD_calves_f_weight_gain"	REAL,
	"DxD_calves_m_weight_gain"	REAL,
	"DxB_calves_f_weight_gain"	REAL,
	"DxB_calves_m_weight_gain"	REAL,
	"BxB_calves_f_weight_gain"	REAL,
	"BxB_calves_m_weight_gain"	REAL,
	"DxD_heifers_less_2_yr_weight_gain"	REAL,
	"DxD_steers_less_2_yr_weight_gain"	REAL,
	"DxB_heifers_less_2_yr_weight_gain"	REAL,
	"DxB_steers_less_2_yr_weight_gain"	REAL,
	"BxB_heifers_less_2_yr_weight_gain"	REAL,
	"BxB_steers_less_2_yr_weight_gain"	REAL,
	"DxD_heifers_more_2_yr_weight_gain"	REAL,
	"DxD_steers_more_2_yr_weight_gain"	REAL,
	"DxB_heifers_more_2_yr_weight_gain"	REAL,
	"DxB_steers_more_2_yr_weight_gain"	REAL,
	"BxB_heifers_more_2_yr_weight_gain"	REAL,
	"BxB_steers_more_2_yr_weight_gain"	REAL,
	"bulls_weight_gain"	REAL,
	"milk_protein_percent_dairy_cows"	REAL,
	"milk_protein_percent_suckler_cows"	REAL,
	"milk_fat_percent_dairy_cows"	REAL,
	"milk_fat_percent_suckler_cows"	REAL
);
INSERT INTO "animal_features_database" VALUES('ireland',40.0,778.0,538.0,600.0,0.0,0.0,0.54,0.72,0.65,0.75,0.74,0.94,0.54,0.72,0.65,0.75,0.74,0.94,0.26,0.15,0.07,0.2,0.13,0.14,0.0,3.55199807135969081e+00,3.2,4.20005062680810059e+00,3.6);
CREATE TABLE "build_info" ("item" TEXT, "value" TEXT);
INSERT INTO "build_info" VALUES('package_version','0.4.0');
INSERT INTO "build_info" VALUES('schema_version','11');
INSERT INTO "build_info" VALUES('sha256:data_sources/schema.sql','30dfb083ec3a7449188edb8a2c58714f088a4f246e0f40e9aa57b1fcaa09b359');
INSERT INTO "build_info" VALUES('sha256:data_sources/country_values.csv','f1cd8071b18e8a43f5bada8e5b37e7754ac09476d07be4aea7114bb9f927d2be');
INSERT INTO "build_info" VALUES('sha256:data_sources/grass.csv','b05830545306becf24e7e11e9337ea36191c194eb6e5ba04e886d50c2f855e15');
INSERT INTO "build_info" VALUES('sha256:data_sources/concentrate.csv','cc7c625dbf64b6fe15f494bf122ce432225e663dc9753f3359293899f327fe25');
INSERT INTO "build_info" VALUES('sha256:data_sources/upstream.csv','6d55a4fc90288fb526ab4fd0375d4d9bf225b204851ae9b7ed6a01e09191ed16');
INSERT INTO "build_info" VALUES('sha256:data_sources/column_metadata.csv','883f4dfbbf823e20bcf7f303a6c27aeff5d1b3d706dc3b4d3e04aee826e1d1fd');
INSERT INTO "build_info" VALUES('sha256:data_sources/row_sources.csv','8f484e3d528d6f0fb3e396da9976a7e9a761c29b674d061d94b6d5d23536dad2');
INSERT INTO "build_info" VALUES('sha256:data_sources/sources.csv','2e9aefefa4740540398d623f335c43b475d40fbedc000012d71574e974b509c2');
INSERT INTO "build_info" VALUES('sha256:data_sources/characterisation_factors_cml.csv','9363acd889736130f2a0345400fdd8fe1518c07837a1f62ada65255261e5a4a5');
INSERT INTO "build_info" VALUES('sha256:data_sources/characterisation_factors_ef31.csv','83e71b07a6858c16227ac3d204a6faeb6d26ab953c84e2c4cdce3af897cce699');
INSERT INTO "build_info" VALUES('sha256:data_sources/volatile_solids_feeds.csv','a82fd583aa0bba0ac398f3cf240b85dbb26efb964b0159c57f2178cf2c06160d');
INSERT INTO "build_info" VALUES('sha256:data_sources/feed_nutrition.csv','245f3a97638612f8f446e415dba34ce1e5ba7b31b55a2fe86712988028e5bae1');
INSERT INTO "build_info" VALUES('sha256:data_sources/concentrate_by_cohort.csv','628abeb7070d5456a304159716bd337c07d744b0907a8d82ba485e73c58125f2');
INSERT INTO "build_info" VALUES('sha256:data_sources/p_excretion_by_cohort.csv','657d31bc731b8e8b4cd44e3eee7e62bd8292f65dcdd7edd3487eac1420cc901d');
INSERT INTO "build_info" VALUES('sha256:data_sources/methane_conversion_factors.csv','1adb1e696da85185889152b7afe893064dba24b535fc8a3f95384e54c79be1a5');
INSERT INTO "build_info" VALUES('sha256:data_sources/manure_storage_n2o_factors.csv','08ce60385245e1b9e1b5bf5759cc3aa86b3725d492754a9b3c935fc747bbee0a');
INSERT INTO "build_info" VALUES('sha256:data_sources/manure_storage_nh3_factors.csv','04934f86acb842aa9c0ab8a052a553deda0edc82ca704f9243a534b30abd84c2');
INSERT INTO "build_info" VALUES('sha256:data_sources/manure_spreading_nh3_factors.csv','8bca3d6b1b92f8179f565bc6f7be814dc1e27726460387c7be443339f33ab4d0');
INSERT INTO "build_info" VALUES('sha256:data_sources/manure_store_names.csv','b5b75a8957c1e2453da2810a178a4d5c4073d0ce0605896cf304556ab8898fe9');
INSERT INTO "build_info" VALUES('sha256:tools/build_database.py','ecd1381d4484adb41e01be45bb386a73980c90474ea507c295c869c01e71a75e');
CREATE TABLE "characterisation_factors_cml" (
	"method"	TEXT,
	"category"	TEXT,
	"flow"	TEXT,
	"compartment"	TEXT,
	"location"	TEXT,
	"unit"	TEXT,
	"value"	REAL,
	"status"	TEXT,
	"source_id"	TEXT,
	"reference"	TEXT,
	"note"	TEXT
);
INSERT INTO "characterisation_factors_cml" VALUES('CML','eutrophication','ammonia','air','default','kg PO4e (kg NH3)-1',0.35,'workbook','cml','Farm LCA TOTAL!P4, Q4; confirmed as CML by the workbook author, 2026-12-14','Applied to NH3-N x 17/14 (N to NH3)');
INSERT INTO "characterisation_factors_cml" VALUES('CML','eutrophication','nitrogen','water','default','kg PO4e (kg N)-1',0.42,'workbook','cml','Farm LCA TOTAL!P4, Q4; confirmed as CML by the workbook author, 2026-12-14','N leached');
INSERT INTO "characterisation_factors_cml" VALUES('CML','eutrophication','phosphorus','water','default','kg PO4e (kg P)-1',3.06,'workbook','cml','Farm LCA TOTAL!Q4; confirmed as CML by the workbook author, 2026-12-14','P leached');
CREATE TABLE "characterisation_factors_ef31" (
	"method"	TEXT,
	"category"	TEXT,
	"flow"	TEXT,
	"compartment"	TEXT,
	"location"	TEXT,
	"unit"	TEXT,
	"value"	REAL,
	"status"	TEXT,
	"source_id"	TEXT,
	"reference"	TEXT,
	"note"	TEXT
);
INSERT INTO "characterisation_factors_ef31" VALUES('EF 3.1','eutrophication_freshwater','phosphorus','water','default','kg P eq (kg P)-1',1.0,'literature','jrc_ef31','EF 3.1 ILCD lciamethods/b53ec18f-7377-4ad3-86eb-cc3f4f276b2b.xml (Eutrophication, freshwater)','EF 3.1 flow: phosphorus, total(Mass,kg,Emissions to water, unspecified)');
INSERT INTO "characterisation_factors_ef31" VALUES('EF 3.1','eutrophication_marine','ammonia','air','IE','kg N eq (kg NH3)-1',0.092,'literature','jrc_ef31','EF 3.1 ILCD lciamethods/b5c619fa-def3-11e6-bf01-fe55135034f3.xml (Eutrophication marine)','EF 3.1 flow: ammonia(Mass,kg,Emissions to air, unspecified)');
INSERT INTO "characterisation_factors_ef31" VALUES('EF 3.1','eutrophication_marine','nitrogen','water','default','kg N eq (kg N)-1',1.0,'literature','jrc_ef31','EF 3.1 ILCD lciamethods/b5c619fa-def3-11e6-bf01-fe55135034f3.xml (Eutrophication marine)','EF 3.1 flow: nitrogen, total (excluding N2)(Mass,kg,Emissions to water, unspecified)');
INSERT INTO "characterisation_factors_ef31" VALUES('EF 3.1','eutrophication_terrestrial','ammonia','air','IE','mol N eq (kg NH3)-1',1.085,'literature','jrc_ef31','EF 3.1 ILCD lciamethods/b5c614d2-def3-11e6-bf01-fe55135034f3.xml (Eutrophication, terrestrial)','EF 3.1 flow: ammonia(Mass,kg,Emissions to air, unspecified)');
CREATE TABLE "column_metadata" (
    "table_name" TEXT, "column_name" TEXT, "unit" TEXT, "description" TEXT, "status" TEXT,
    "source_id" TEXT, "reference" TEXT, "workbook_cell" TEXT, "note" TEXT,
    "checked_against" TEXT, "checked_on" TEXT, "check_result" TEXT
);
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_country','','country key','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_net_energy_for_maintenance_non_lactating_cow','MJ day-1 kg-0.75','Cfi, net energy for maintenance coefficient (Eq 10.3)','ipcc','ipcc2006_v4_ch10','Table 10.4, p. 10.16','REFS!F8','','IPCC 2006 Vol 4 Ch 10 Table 10.4, p. 10.16; 2019 Refinement Table 10.4, p. 10.24 (same value)','2026-12-27','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_net_energy_for_maintenance_lactating_cow','MJ day-1 kg-0.75','Cfi, net energy for maintenance coefficient (Eq 10.3)','ipcc','ipcc2006_v4_ch10','Table 10.4, p. 10.16','REFS!F9','','IPCC 2006 Vol 4 Ch 10 Table 10.4, p. 10.16; 2019 Refinement Table 10.4, p. 10.24 (same value)','2026-12-27','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_net_energy_for_maintenance_bulls','MJ day-1 kg-0.75','Cfi, net energy for maintenance coefficient (Eq 10.3)','ipcc','ipcc2006_v4_ch10','Table 10.4, p. 10.16','REFS!F10','','IPCC 2006 Vol 4 Ch 10 Table 10.4, p. 10.16; 2019 Refinement Table 10.4, p. 10.24 (same value)','2026-12-27','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_feeding_situation_pasture','dimensionless','Ca, activity coefficient, pasture (Eq 10.4)','ipcc','ipcc2019_v4_ch10','Table 10.5, p. 10.25; Eq 10.4, p. 10.24','REFS!F11','Charged for the share of the day outdoors; until 0.4.0 for all 24 hours (dossier C9)','IPCC 2006 Guidelines Vol 4 Ch 10, Table 10.5, p. 10.17 (same value); IPCC 2019 Refinement, p. 10.25','2026-12-23','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_feeding_situation_large_area','dimensionless','Ca, activity coefficient, large grazing area (Eq 10.4)','ipcc','ipcc2019_v4_ch10','Table 10.5, p. 10.25; Eq 10.4, p. 10.24','REFS!F12','Charged for the share of the day outdoors; until 0.4.0 for all 24 hours (dossier C9)','IPCC 2006 Guidelines Vol 4 Ch 10, Table 10.5, p. 10.17 (same value); IPCC 2019 Refinement, p. 10.25','2026-12-23','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_feeding_situation_stall','dimensionless','Ca, activity coefficient, stall (0) (Eq 10.4)','ipcc','ipcc2019_v4_ch10','Table 10.5, p. 10.25; Eq 10.4, p. 10.24','','Charged for the share of the day indoors since 0.4.0 (dossier C9)','IPCC 2006 Guidelines Vol 4 Ch 10, Table 10.5, p. 10.17 (same value); IPCC 2019 Refinement, p. 10.25','2026-12-23','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_net_energy_for_growth_females','dimensionless','C, growth coefficient, females (Eq 10.6)','ipcc','ipcc2006_v4_ch10','Eq 10.6, p. 10.17','REFS!F13','','IPCC 2006 Vol 4 Ch 10 Eq 10.6, p. 10.17; 2019 Refinement Eq 10.6, p. 10.25 (same value)','2026-12-27','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_net_energy_for_growth_castrates','dimensionless','C, growth coefficient, castrates (Eq 10.6)','ipcc','ipcc2006_v4_ch10','Eq 10.6, p. 10.17','REFS!F14','','IPCC 2006 Vol 4 Ch 10 Eq 10.6, p. 10.17; 2019 Refinement Eq 10.6, p. 10.25 (same value)','2026-12-27','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_net_energy_for_growth_bulls','dimensionless','C, growth coefficient, bulls (Eq 10.6)','ipcc','ipcc2006_v4_ch10','Eq 10.6, p. 10.17','REFS!F15','1.0 until 0.4.0 (dossier F1). The workbook lists 1.2 but its Bulls sheet uses the castrate value, 1 (Bulls!J4 reads REFS!F14). No effect while bulls gain no weight','IPCC 2006 Vol 4 Ch 10 Eq 10.6, p. 10.17; 2019 Refinement Eq 10.6, p. 10.25 (same value)','2026-12-24','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_net_energy_for_pregnancy','dimensionless','Cpregnancy (Eq 10.13)','ipcc','ipcc2006_v4_ch10','Table 10.7, p. 10.20','REFS!F16','','IPCC 2006 Vol 4 Ch 10 Table 10.7, p. 10.20; 2019 Refinement Table 10.7, p. 10.29 (same value)','2026-12-27','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_fracGASM_total_ammonia_nitrogen_pasture_range_paddock_deposition','kg NH3-N (kg TAN)-1','NH3 loss from TAN in urine and dung deposited at pasture','inventory','iir2026','Section 5.2.1, p. 116','REFS!B44','6% of the ammoniacal N, all cattle (Misselbrook and Gilhespy 2023, the UK ammonia inventory, which the workbook also names)','IIR 2026 section 5.2.1, p. 116','2026-12-27','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_cpp_pasture_range_paddock_for_dairy_and_non_dairy_direct_n2o','kg N2O-N (kg N)-1','EF3 PRP, cattle, one combined value for urine and dung (0.02 x 0.44)','workbook','nir2021','page not traced','REFS!B34','Not read by the calculations since 0.4.0: grazing N2O uses ef_prp_n2o_cattle_urine and ef_prp_n2o_cattle_dung (dossier D9b). Kept as the workbook value. Workbook note: 2021 NIR, aggregate urine plus dung EF 56% lower than the IPCC default. The NID 2026 combined figure is 0.0086','NID 2026 Annex 3.3.F, p. 368','2026-12-27','differs from inventory');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_prp_n2o_cattle_urine','kg N2O-N (kg N)-1','EF3, direct N2O from urine N deposited by grazing cattle','inventory','nid2026','Table 5.6, p. 183 (Krol et al. 2016)','none','','NID 2026 Table 5.6, p. 183','2026-12-27','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_prp_n2o_cattle_dung','kg N2O-N (kg N)-1','EF3, direct N2O from dung N deposited by grazing cattle','inventory','nid2026','Table 5.6, p. 183 (Krol et al. 2016)','none','','NID 2026 Table 5.6, p. 183','2026-12-27','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_nex_dung_n_per_kg_dmi_dairy','kg N (kg DM)-1','Dairy cows: N in dung per kg dry matter eaten','inventory','nid2026','Annex 3.3.E, p. 366 (Burke et al. 2008)','none','','NID 2026 Annex 3.3.E, p. 366','2026-12-27','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_nex_urine_share_diet_n_slope','(% N in diet)-1','Other cattle: urine share of N excreted = slope x % N in diet + intercept','inventory','nid2026','Annex 3.3.E, p. 366 (De Prado et al. 2006)','none','The NID prints Nurine = (0.1369 x % N in diet) + 0.262 without a unit; as kg N a year it would be under 1 kg, so it is read as the urine share of N excreted','NID 2026 Annex 3.3.E, p. 366','2026-12-27','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_nex_urine_share_intercept','dimensionless','Other cattle: urine share of N excreted = slope x % N in diet + intercept','inventory','nid2026','Annex 3.3.E, p. 366 (De Prado et al. 2006)','none','As ef_nex_urine_share_diet_n_slope','NID 2026 Annex 3.3.E, p. 366','2026-12-27','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_direct_n2o_emissions_soils','kg N2O-N (kg N)-1','EF1, direct N2O from manure N spread on land','ipcc','ipcc2019_v4_ch11','Table 11.1 (Updated), p. 11.13, other N inputs (animal manures, footnote 6), wet climate','REFS!B32','Workbook 0.01 (IPCC 2006 aggregate); CRT 2026 3.D.1.b.i IEF 0.00592','IPCC 2019 Refinement Vol 4 Ch 11 Table 11.1, p. 11.13','2026-12-27','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_indirect_n2o_atmospheric_deposition_to_soils_and_water','kg N2O-N (kg NH3-N + NOx-N volatilised)-1','EF4','inventory','nid2026','Eq 11.9, p. 185','REFS!B37','','NID 2026 Eq 11.9, p. 185','2026-12-27','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_indirect_n2o_from_leaching_and_runoff','kg N2O-N (kg N leached)-1','EF5','inventory','nid2026','Eq 11.10, p. 185','REFS!B39 (0.0075, IPCC 2006)','Workbook 0.0075 (IPCC 2006); 0.011 also in the 2019 Refinement, Table 11.3','NID 2026 Eq 11.10, p. 185; CRT 2026 Table3.D, 3.D.2.b IEF (2020), the same','2026-12-27','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_mcf_liquid_tank','fraction','MCF, slurry tank, 6 months, cool temperate moist climate','ipcc','ipcc2019_v4_ch10','Table 10.17, p. 10.69; NID 2026 p. 176','REFS!AU2 (temperature 10 C, REFS!AO2)','Was 0.17 (IPCC 2006 Table 10.17, 10 C, no crust; Farm LCA workbook). Also used for pit storage, deep bedding and cattle_nid_default: NID 2026 p. 176 gives 21% for both','IPCC 2019 Refinement Vol 4 Ch 10 Table 10.17, p. 10.69; NID 2026 p. 176','2026-12-15','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_mcf_solid_storage','fraction','MCF, solid storage (a heap), cool climate','ipcc','ipcc2019_v4_ch10','Table 10.17 (updated), p. 10.68','REFS!AP39, AY2 (0.02 at 10 C; REFS!F21 holds 0.04)','Was 0.10 until 0.4.0, with no source; it equals the workbook''s crusted slurry tank (REFS!AT2). The inventory has no heaps for cattle (CRT 2026 Table 3.B(b), 2020). Deep bedding is a store of its own, 21%','IPCC 2019 Refinement Vol 4 Ch 10 Table 10.17, p. 10.68; IPCC 2006 Table 10.17 (same value)','2026-12-27','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_mcf_anaerobic_digestion','fraction','MCF, anaerobic digestion','ipcc','ipcc2019_v4_ch10','Table 10.17 (updated), p. 10.69: high leakage, low quality technology, high quality gastight storage, 9.59%','none (the workbook uses 0.05, REFS!AP30; REFS!F22 holds 0 and is read by nothing)','No herd file uses biodigester','IPCC 2019 Vol. 4 Ch. 10 Table 10.17, p. 10.69','2026-12-24','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_urea','kg N2O-N (kg N)-1','EF1, urea','inventory','nid2026','Table 5.6, p. 183 (Harty et al. 2016)','REFS!B30','Workbook note: 2019 NIR','NID 2026 Table 5.6, p. 183','2026-12-27','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_urea_and_nbpt','kg N2O-N (kg N)-1','EF1, urea + NBPT','inventory','nid2026','Table 5.6, p. 183 (Harty et al. 2016)','REFS!B31','Workbook note: 2019 NIR','NID 2026 Table 5.6, p. 183','2026-12-27','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_nh3_urea','g NH3 (kg N)-1','NH3 from urea, as printed; read as FracGASF (IPCC 2019 Eq. 11.9), kg NH3-N per kg N (/ 1000 x 14/17, units.py). NH3 only: NOx is not counted (NID 2026 p. 185, negligible)','inventory','iir2026','Annex E Table E.8, Urea (Inventory Guidebook 2023), every year 1990-2024; the inventory NID 2026 p. 185 names for FracGASF','REFS!B40','Since 0.4.0 (dossier Q6, owner 2026-12-21); was ef_fracGASF_urea_fertilisers_to_nh3_and_nox = 0.45 kg NH3-N per kg N, the EFmax of the UK ammonia model (Misselbrook et al. 2016 report, Table A11), a ceiling before its rate, rain and temperature modifiers','IIR 2026 Annex E Table E.8','2026-12-21','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_nh3_urea_and_nbpt','g NH3 (kg N)-1','NH3 from protected (stabilised) urea, as printed; read as FracGASF (IPCC 2019 Eq. 11.9), kg NH3-N per kg N (/ 1000 x 14/17, units.py). NH3 only','inventory','iir2026','Annex E Table E.8, Stabilised urea products (CS), every year 1990-2024','REFS!B41','Since 0.4.0 (dossier Q6); = urea 195 x 0.215 (Forrestal et al. 2016), the same ratio as the workbook. Was ef_fracGASF_urea_and_nbpt_to_nh3_and_nox = 0.45 x 0.215 = 0.09675','IIR 2026 Annex E Table E.8','2026-12-21','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_frac_leach_runoff','kg N (kg N)-1','FracLEACH-(H)','inventory','crt2026','Table3.D, FracLEACH 0.1 (2020)','REFS!B46','Read for fertiliser, grazing and spreading','CRT 2026 Table3.D, FracLEACH-(H), 2020','2026-12-15','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_ammonium_nitrate','kg N2O-N (kg N)-1','EF1, CAN / AN','inventory','nid2026','Table 5.6, p. 183 (Harty et al. 2016; Roche et al. 2016)','REFS!B29','Workbook note: 2019 NIR. CRT 2026 3.D.1.a IEF 0.0121 (2020), for all fertilisers together','NID 2026 Table 5.6, p. 183','2026-12-27','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_nh3_ammonium_fertilisers','g NH3 (kg N)-1','NH3 from CAN and other non-urea N fertiliser, as printed; read as FracGASF (IPCC 2019 Eq. 11.9), kg NH3-N per kg N (/ 1000 x 14/17, units.py). NH3 only','inventory','iir2026','Annex E Table E.8, CAN, ammonium nitrate, NPK, NK and NP mixtures (Inventory Guidebook 2023; IIR s. 5.3.1 pp. 119-120 for the mixtures), every year 1990-2024','REFS!B42','Since 0.4.0 (dossier Q6); was ef_fracGASF_ammonium_fertilisers_to_nh3_and_nox = 0.02 (workbook, "UK NIR NH3"). Ammonium sulphate and other straight N (84 g, about 1% of fertiliser N in 2020) are not separated: the package takes one total_n_fert','IIR 2026 Annex E Table E.8','2026-12-21','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','Frac_P_Leach','kg P (kg P)-1','fraction of P lost by leaching','literature','gcbb12189','Table 3, ''All P amendments'', and text, printed p. 1038','REFS!B47','Applied to fertiliser P, spread manure P and P excreted at pasture; the paper does not say whether its ''P amendments'' include dung dropped while grazing. Until 0.4.0 also applied, in error, to urea and AN N (dossier Q7)','doi:10.1111/gcbb.12189, Table 3 and p. 1038; NID 2026 text searched, no value given','2026-12-23','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_urea_co2','t C (t urea)-1','EF, urea CO2 (Eq 11.13)','ipcc','ipcc2006_v4_ch11','Eq 11.13, default 0.20','Farm!F4 (0.2 typed in the formula)','Applied to kg of product (urea, 46% N), not to kg of N. Farm!F4 turns kg N into product with /0.27, the N content of CAN and not of urea (46%), so the workbook result for urea is 1.7 times too high; not copied here','IPCC 2006 Vol. 4 Annex 1 p. A1.56 (default 0.20) and Annex 2 Eq 11.13; IPCC 2019 Ch. 11 p. 11.27 (no refinement); NID 2026 p. 188. IPCC 2006 Vol. 4 Ch. 11 p. 11.34','2026-12-27','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_lime_co2','t C (t limestone)-1','EF, limestone CO2 (Eq 11.12)','ipcc','ipcc2006_v4_ch11','Eq 11.12, default 0.12 for limestone','Farm!F4 (0.12 typed in the formula)','Applied to kg of limestone','IPCC 2006 Vol. 4 Annex 1 p. A1.55 (default 0.12) and Annex 2 Eq 11.12; IPCC 2019 Ch. 11 p. 11.27 (no refinement); NID 2026 p. 187. IPCC 2006 Vol. 4 Ch. 11 p. 11.29','2026-12-27','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_nex_gross_energy_per_kg_dm','MJ (kg DM)-1','N intake: gross energy per kg dietary dry matter (Eq 10.32)','inventory','nid2026','Annex 3.3.E, Eq 10.32, p. 365','none (workbook uses 18.45)','NID cites O''Mara (2006); the IPCC 2006 default is 18.45','NID 2026 Annex 3.3.E, Eq 10.32, p. 365','2026-12-27','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_nex_protein_to_n','kg protein (kg N)-1','dietary protein to N, also tissue protein to N in the weight-gain term (Eq 10.32, 10.33)','inventory','nid2026','Annex 3.3.E, Eq 10.32, p. 365','Milking_cows!Q4 (6.25)','','NID 2026 Annex 3.3.E, Eq 10.32, p. 365','2026-12-27','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_nex_milk_protein_to_n','kg protein (kg N)-1','milk protein to milk N (Eq 10.33)','inventory','nid2026','Annex 3.3.E, Eq 10.33, p. 366','none','','NID 2026 Annex 3.3.E, Eq 10.33, p. 366','2026-12-27','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_nex_gain_protein_intercept','g protein (kg gain)-1','N retained in weight gain: 268 in (268 - 7.03 NEg/WG) (Eq 10.33; NRC 1996 Eq 3-8)','inventory','nid2026','Annex 3.3.E, Eq 10.33, p. 366','none','','NID 2026 Annex 3.3.E, Eq 10.33, p. 366','2026-12-27','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_nex_gain_protein_neg_slope','g protein (MJ NEg)-1','N retained in weight gain: 7.03 in (268 - 7.03 NEg/WG) (Eq 10.33; NRC 1996 Eq 3-8)','inventory','nid2026','Annex 3.3.E, Eq 10.33, p. 366','none','','NID 2026 Annex 3.3.E, Eq 10.33, p. 366','2026-12-27','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_rem_constant','dimensionless','REM constant (Eq 10.14)','ipcc','ipcc2006_v4_ch10','Eq 10.14, p. 10.20','Milking_cows!C4','','IPCC 2006 Vol 4 Ch 10 Eq 10.14, p. 10.20; 2019 Refinement Eq 10.14, p. 10.29 (same value)','2026-12-15','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_rem_de_slope','10^-3 (% DE)-1','REM coefficient on digestible energy (Eq 10.14)','ipcc','ipcc2006_v4_ch10','Eq 10.14, p. 10.20','Milking_cows!C4','Stored as printed; the power of ten 10^-3 is applied on read (units.py)','IPCC 2006 Vol 4 Ch 10 Eq 10.14, p. 10.20; 2019 Refinement Eq 10.14, p. 10.29 (same value)','2026-12-15','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_rem_de_squared','10^-5 (% DE)-2','REM coefficient on digestible energy squared (Eq 10.14)','ipcc','ipcc2006_v4_ch10','Eq 10.14, p. 10.20','Milking_cows!C4','Stored as printed; the power of ten 10^-5 is applied on read (units.py)','IPCC 2006 Vol 4 Ch 10 Eq 10.14, p. 10.20; 2019 Refinement Eq 10.14, p. 10.29 (same value)','2026-12-15','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_rem_de_inverse','% DE','REM coefficient on 1 / digestible energy (Eq 10.14)','ipcc','ipcc2006_v4_ch10','Eq 10.14, p. 10.20','Milking_cows!C4','','IPCC 2006 Vol 4 Ch 10 Eq 10.14, p. 10.20; 2019 Refinement Eq 10.14, p. 10.29 (same value)','2026-12-15','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_reg_constant','dimensionless','REG constant (Eq 10.15)','ipcc','ipcc2006_v4_ch10','Eq 10.15, p. 10.21','Milking_cows!D4','','IPCC 2006 Vol 4 Ch 10 Eq 10.15, p. 10.21; 2019 Refinement Eq 10.15, p. 10.30 (same value)','2026-12-15','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_reg_de_slope','10^-3 (% DE)-1','REG coefficient on digestible energy (Eq 10.15)','ipcc','ipcc2006_v4_ch10','Eq 10.15, p. 10.21','Milking_cows!D4','Stored as printed; the power of ten 10^-3 is applied on read (units.py)','IPCC 2006 Vol 4 Ch 10 Eq 10.15, p. 10.21; 2019 Refinement Eq 10.15, p. 10.30 (same value)','2026-12-15','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_reg_de_squared','10^-5 (% DE)-2','REG coefficient on digestible energy squared (Eq 10.15)','ipcc','ipcc2006_v4_ch10','Eq 10.15, p. 10.21','Milking_cows!D4','Stored as printed; the power of ten 10^-5 is applied on read (units.py)','IPCC 2006 Vol 4 Ch 10 Eq 10.15, p. 10.21; 2019 Refinement Eq 10.15, p. 10.30 (same value)','2026-12-15','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_reg_de_inverse','% DE','REG coefficient on 1 / digestible energy (Eq 10.15)','ipcc','ipcc2006_v4_ch10','Eq 10.15, p. 10.21','Milking_cows!D4','','IPCC 2006 Vol 4 Ch 10 Eq 10.15, p. 10.21; 2019 Refinement Eq 10.15, p. 10.30 (same value)','2026-12-15','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_metabolic_weight_exponent','dimensionless','exponent on live weight (Eq 10.3) and on relative weight (Eq 10.6)','ipcc','ipcc2006_v4_ch10','Eq 10.3, p. 10.15; Eq 10.6, p. 10.17','Milking_cows!H4, Steers!J4','','IPCC 2006 Vol 4 Ch 10 Eq 10.3 and 10.6, p. 10.15 and 10.17; 2019 Refinement p. 10.23 and 10.25 (same value)','2026-12-15','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_neg_coefficient','dimensionless','coefficient in net energy for growth (Eq 10.6)','ipcc','ipcc2006_v4_ch10','Eq 10.6, p. 10.17','Steers!J4','','IPCC 2006 Vol 4 Ch 10 Eq 10.6, p. 10.17; 2019 Refinement Eq 10.6, p. 10.25 (same value)','2026-12-15','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_neg_gain_exponent','dimensionless','exponent on daily weight gain in net energy for growth (Eq 10.6)','ipcc','ipcc2006_v4_ch10','Eq 10.6, p. 10.17','Steers!J4','','IPCC 2006 Vol 4 Ch 10 Eq 10.6, p. 10.17; 2019 Refinement Eq 10.6, p. 10.25 (same value)','2026-12-15','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_nel_constant','MJ (kg milk)-1','net energy for lactation, constant (Eq 10.8)','ipcc','ipcc2006_v4_ch10','Eq 10.8, p. 10.18','Milking_cows!K4','NID 2026 uses another equation: 0.376 fat + 0.209 protein + 0.948 (p. 168); it belongs to the French energy system. Eq 10.8 kept (dossier D3)','IPCC 2006 Vol 4 Ch 10 Eq 10.8, p. 10.18; 2019 Refinement Eq 10.8, p. 10.26 (same value)','2026-12-15','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_nel_fat_slope','MJ (kg milk)-1 (% fat)-1','net energy for lactation, coefficient on milk fat (Eq 10.8)','ipcc','ipcc2006_v4_ch10','Eq 10.8, p. 10.18','Milking_cows!K4','As ef_nel_constant','IPCC 2006 Vol 4 Ch 10 Eq 10.8, p. 10.18; 2019 Refinement Eq 10.8, p. 10.26 (same value)','2026-12-15','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_vs_urinary_energy_fraction','fraction of GE','UE, urinary energy in volatile solids (Eq 10.24)','ipcc','ipcc2006_v4_ch10','Eq 10.24, p. 10.42','Milking_cows!P4, X4','Not used since 0.4.0: volatile solids follow O''Mara (2006), table volatile_solids_feeds','IPCC 2006 Vol 4 Ch 10 Eq 10.24, p. 10.42; 2019 Refinement Eq 10.24, p. 10.65 (same value)','2026-12-15','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_vs_ash_fraction','fraction of dry matter intake','ASH, ash content of manure in volatile solids (Eq 10.24)','ipcc','ipcc2006_v4_ch10','Eq 10.24, p. 10.42 (0.08 for cattle)','Milking_cows!P4, X4','The 2019 Refinement example, 0.06, is for sows. Not used since 0.4.0: volatile solids follow O''Mara (2006), table volatile_solids_feeds','IPCC 2006 Vol 4 Ch 10 Eq 10.24, p. 10.42 (0.08 for cattle); 2019 Refinement p. 10.65 gives no new cattle value','2026-12-15','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_vs_gross_energy_per_kg_dm','MJ (kg DM)-1','gross energy per kg dietary dry matter in volatile solids (Eq 10.24)','ipcc','ipcc2006_v4_ch10','Eq 10.24, p. 10.42','Milking_cows!P4, X4','N intake uses 18.8 (NID 2026 Eq 10.32, ef_nex_gross_energy_per_kg_dm). Not used since 0.4.0: volatile solids follow O''Mara (2006), table volatile_solids_feeds','IPCC 2006 Vol 4 Ch 10 Eq 10.24, p. 10.42; 2019 Refinement Eq 10.24, p. 10.65 (same value)','2026-12-15','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_manure_b0_dairy_cows','m3 CH4 (kg VS)-1','B0, maximum methane from manure (Eq 10.23), dairy cows; stored manure and dung at pasture','ipcc','ipcc2019_v4_ch10','Table 10.16A, p. 10.67 (Western Europe)','Milking_cows!R4, AJ4','Was 0.10 for all cattle (Farm LCA workbook, no source; the IPCC value for buffalo). One B0 for stored manure and pasture, as O''Mara (2006, PDF pp. 15, 22) and the inventory','IPCC 2019 Refinement Vol 4 Ch 10 Table 10.16A, p. 10.67; CRT 2026 Table3.B(a)','2026-12-15','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_manure_b0_other_cattle','m3 CH4 (kg VS)-1','B0, maximum methane from manure (Eq 10.23), all other cattle; stored manure and dung at pasture','ipcc','ipcc2019_v4_ch10','Table 10.16A, p. 10.67 (Western Europe)','Milking_cows!R4, AJ4','Was 0.10 for all cattle (Farm LCA workbook, no source; the IPCC value for buffalo). One B0 for stored manure and pasture, as O''Mara (2006, PDF pp. 15, 22) and the inventory','IPCC 2019 Refinement Vol 4 Ch 10 Table 10.16A, p. 10.67; CRT 2026 Table3.B(a)','2026-12-15','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_mcf_pasture','fraction','MCF, dung deposited at pasture','ipcc','ipcc2019_v4_ch10','Table 10.17, p. 10.69; NID 2026 p. 176','Milking_cows!R4','Was 0.02 (Farm LCA workbook; the IPCC 2006 value for a warm climate). IPCC pairs 0.0047 with B0 0.19 for all animals; the inventory uses each animal''s own B0','IPCC 2019 Refinement Vol 4 Ch 10 Table 10.17, p. 10.69; NID 2026 p. 176','2026-12-15','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_tan_fraction_of_n','kg TAN (kg N)-1','ammoniacal N (TAN) as a share of N, at pasture, in the house, in the store and at spreading','inventory','iir2026','Section 5.2.1, p. 115','Milking_cows!T4, Z4, AF4, AY4','The TAN in cattle manure is assumed to be 60 per cent. Used at each step, as in the workbook; whether to set it back to 60% after each step is open (Known issues)','IIR 2026 section 5.2.1, p. 115','2026-12-27','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ratio_n2_to_n2o_manure_storage','kg N2-N (kg N2O-N)-1','N2 lost from stored manure per kg of its direct N2O (R_N2(N2O)); taken off the N that reaches the field','ipcc','ipcc2019_v4_ch10','IPCC 2019 Refinement, Eq 10.34b (NEW) and Table 10.23 (NEW), pp. 10.95 and 10.99; range 1-10; from Webb and Misselbrook (2004)','','IPCC 2019 method: the 2006 Guidelines have no N2 factor, only one total N loss per store (2006 Table 10.23, p. 10.67). The Farm LCA workbook does not take N2 off and NID 2026 (p. 182) does not mention it. Germany uses the same ratio of 3 (German IIR 2026); the national ammonia inventory takes N2 off with EMEP/EEA Guidebook factors (IIR 2026 p. 115). Since 0.4.0 (dossier F28, owner 2026-12-23)','IPCC 2019 Refinement Vol 4 Ch 10, Table 10.23','2026-12-23','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_p_per_n_excreted','kg P2O5 (kg N)-1','P2O5 per kg N in cattle slurry (1.8 / 5); not used since 0.4.0','workbook','farm_lca_workbook','no source note in the workbook','Milking_cows!W4, BE4','Written 1.8/5 in the workbook and used as P until 0.4.0 (a bug: P was 2.3 times too high). It is P2O5: S.I. 605/2017 Table 7, cattle slurry 5.0 kg N and 0.8 kg P (= 1.83 kg P2O5) per m3. Not used since 0.4.0: P excreted comes from p_excretion_by_cohort. Kept for the record','S.I. 605/2017, Schedule 2 Table 7','2026-12-18','superseded');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_allocation_live_weight_energy','MJ (kg live weight)-1','energy in live weight sold, for milk / meat allocation','literature','brook2022','section Life cycle assessment goal and scope: gross energy contents of 2.5 and 12.4 MJ per kg FPCM and live weight','Products!O6:O14','12.4 MJ per kg live weight as printed (12.36 rounded). The paper cites Soteriades et al. (2018), doi 10.1016/j.jclepro.2018.08.206, which describes the method (p. 1243) but does not print the values in its text. Until 2026-12-23 wrongly recorded as not in the workbook (the sheet is hidden). The dairy standard uses another basis, net energy: 3.1 MJ per kg FPCM, 15 per kg live weight of cows, 11 of heifers and fattened calves (IDF Bulletin 520/2022)','Brook et al. 2022','2026-12-23','current');
INSERT INTO "column_metadata" VALUES('emissions_factors_database','ef_allocation_milk_energy','MJ (kg milk)-1','energy in milk sold, for milk / meat allocation','literature','brook2022','section Life cycle assessment goal and scope: gross energy contents of 2.5 and 12.4 MJ per kg FPCM and live weight','Products!O4','2.5 MJ per kg as printed, there per kg of fat and protein corrected milk (FPCM); here per kg of milk as sold. The paper cites Soteriades et al. (2018), doi 10.1016/j.jclepro.2018.08.206, which describes the method (p. 1243) but does not print the values in its text. Until 2026-12-23 wrongly recorded as not in the workbook (the sheet is hidden). The dairy standard uses another basis, net energy: 3.1 MJ per kg FPCM, 15 per kg live weight of cows, 11 of heifers and fattened calves (IDF Bulletin 520/2022)','Brook et al. 2022','2026-12-23','current');
INSERT INTO "column_metadata" VALUES('animal_features_database','ef_country','','country key','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('animal_features_database','birth_weight','kg','birth weight','literature','henn2023','p. 5 (assumed there)','none (Animals!J22, L22 start calves at 30 kg)','No calculation reads it','Henn et al. 2023 p. 5','2026-12-24','current');
INSERT INTO "column_metadata" VALUES('animal_features_database','mature_weight_bulls','kg','mature weight, bulls','literature','henn2023','p. 5, breeding bulls','none','773 until 0.4.0, with no source (dossier W2)','Henn et al. 2023 p. 5','2026-12-24','current');
INSERT INTO "column_metadata" VALUES('animal_features_database','mature_weight_dairy_cows','kg','mature weight, dairy cows','literature','omara2006','PDF p. 11 (printed p. 3), mean live weight of dairy cows','none','NID 2026: dairy cow 535 kg (DAFM, p. 168)','O''Mara 2006; Henn et al. 2023 p. 5 (538 kg); NID 2026 p. 168 (535 kg)','2026-12-24','differs from inventory');
INSERT INTO "column_metadata" VALUES('animal_features_database','mature_weight_suckler_cows','kg','mature weight, suckler cows','literature','omara2006','PDF p. 20 (printed p. 12), mean live weight of suckler cows at the start of winter housing','none','','O''Mara 2006; Henn et al. 2023 p. 5 (600 kg)','2026-12-24','current');
INSERT INTO "column_metadata" VALUES('animal_features_database','dairy_cows_weight_gain','kg day-1','liveweight gain, dairy_cows','literature','henn2023','p. 5 (adults keep a constant weight)','none (Animals!W is a drop-down list)','','Henn et al. 2023, p. 5','2026-12-27','current');
INSERT INTO "column_metadata" VALUES('animal_features_database','suckler_cows_weight_gain','kg day-1','liveweight gain, suckler_cows','literature','henn2023','p. 5 (adults keep a constant weight)','none (Animals!W is a drop-down list)','','Henn et al. 2023, p. 5','2026-12-27','current');
INSERT INTO "column_metadata" VALUES('animal_features_database','DxD_calves_f_weight_gain','kg day-1','liveweight gain, DxD_calves_f','literature','henn2023','Method: sections 2.2 and 2.3, p. 3 (ICBF slaughter age and weight). Value: mean of the yearly gains of 2012-2020, as in the livestock_generation database, commit c0fb7c4 (2023-07-26)','none (Animals!W is a drop-down list)','The paper prints no table of gains; its author confirmed the values and supplied the yearly gains of 2006-2020 (2026-12-15). NID 2026 Annex 3.3 Table 5.13: 0.75 kg a day in 2020, one value for all breed groups','Henn et al. 2023 (method) and its author''s yearly gains, 2012-2020 mean; NID 2026 Annex 3.3 Table 5.13','2026-12-15','differs from inventory');
INSERT INTO "column_metadata" VALUES('animal_features_database','DxD_calves_m_weight_gain','kg day-1','liveweight gain, DxD_calves_m','literature','henn2023','Method: sections 2.2 and 2.3, p. 3 (ICBF slaughter age and weight). Value: mean of the yearly gains of 2012-2020, as in the livestock_generation database, commit c0fb7c4 (2023-07-26)','none (Animals!W is a drop-down list)','The paper prints no table of gains; its author confirmed the values and supplied the yearly gains of 2006-2020 (2026-12-15). NID 2026 Annex 3.3 Table 5.13: 0.83 kg a day in 2020, one value for all breed groups','Henn et al. 2023 (method) and its author''s yearly gains, 2012-2020 mean; NID 2026 Annex 3.3 Table 5.13','2026-12-15','differs from inventory');
INSERT INTO "column_metadata" VALUES('animal_features_database','DxB_calves_f_weight_gain','kg day-1','liveweight gain, DxB_calves_f','literature','henn2023','Method: sections 2.2 and 2.3, p. 3 (ICBF slaughter age and weight). Value: mean of the yearly gains of 2012-2020, as in the livestock_generation database, commit c0fb7c4 (2023-07-26)','none (Animals!W is a drop-down list)','The paper prints no table of gains; its author confirmed the values and supplied the yearly gains of 2006-2020 (2026-12-15). NID 2026 Annex 3.3 Table 5.13: 0.75 kg a day in 2020, one value for all breed groups','Henn et al. 2023 (method) and its author''s yearly gains, 2012-2020 mean; NID 2026 Annex 3.3 Table 5.13','2026-12-15','differs from inventory');
INSERT INTO "column_metadata" VALUES('animal_features_database','DxB_calves_m_weight_gain','kg day-1','liveweight gain, DxB_calves_m','literature','henn2023','Method: sections 2.2 and 2.3, p. 3 (ICBF slaughter age and weight). Value: mean of the yearly gains of 2012-2020, as in the livestock_generation database, commit c0fb7c4 (2023-07-26)','none (Animals!W is a drop-down list)','The paper prints no table of gains; its author confirmed the values and supplied the yearly gains of 2006-2020 (2026-12-15). NID 2026 Annex 3.3 Table 5.13: 0.83 kg a day in 2020, one value for all breed groups','Henn et al. 2023 (method) and its author''s yearly gains, 2012-2020 mean; NID 2026 Annex 3.3 Table 5.13','2026-12-15','differs from inventory');
INSERT INTO "column_metadata" VALUES('animal_features_database','BxB_calves_f_weight_gain','kg day-1','liveweight gain, BxB_calves_f','literature','henn2023','Method: sections 2.2 and 2.3, p. 3 (ICBF slaughter age and weight). Value: mean of the yearly gains of 2012-2020, as in the livestock_generation database, commit c0fb7c4 (2023-07-26)','none (Animals!W is a drop-down list)','The paper prints no table of gains; its author confirmed the values and supplied the yearly gains of 2006-2020 (2026-12-15). NID 2026 Annex 3.3 Table 5.13: 0.75 kg a day in 2020, one value for all breed groups','Henn et al. 2023 (method) and its author''s yearly gains, 2012-2020 mean; NID 2026 Annex 3.3 Table 5.13','2026-12-15','differs from inventory');
INSERT INTO "column_metadata" VALUES('animal_features_database','BxB_calves_m_weight_gain','kg day-1','liveweight gain, BxB_calves_m','literature','henn2023','Method: sections 2.2 and 2.3, p. 3 (ICBF slaughter age and weight). Value: mean of the yearly gains of 2012-2020, as in the livestock_generation database, commit c0fb7c4 (2023-07-26)','none (Animals!W is a drop-down list)','The paper prints no table of gains; its author confirmed the values and supplied the yearly gains of 2006-2020 (2026-12-15). NID 2026 Annex 3.3 Table 5.13: 0.83 kg a day in 2020, one value for all breed groups','Henn et al. 2023 (method) and its author''s yearly gains, 2012-2020 mean; NID 2026 Annex 3.3 Table 5.13','2026-12-15','differs from inventory');
INSERT INTO "column_metadata" VALUES('animal_features_database','DxD_heifers_less_2_yr_weight_gain','kg day-1','liveweight gain, DxD_heifers_less_2_yr','literature','henn2023','Method: sections 2.2 and 2.3, p. 3 (ICBF slaughter age and weight). Value: mean of the yearly gains of 2012-2020, as in the livestock_generation database, commit c0fb7c4 (2023-07-26)','none (Animals!W is a drop-down list)','The paper prints no table of gains; its author confirmed the values and supplied the yearly gains of 2006-2020 (2026-12-15). NID 2026 Annex 3.3 Table 5.13: 0.74 kg a day in 2020, one value for all breed groups','Henn et al. 2023 (method) and its author''s yearly gains, 2012-2020 mean; NID 2026 Annex 3.3 Table 5.13','2026-12-15','differs from inventory');
INSERT INTO "column_metadata" VALUES('animal_features_database','DxD_steers_less_2_yr_weight_gain','kg day-1','liveweight gain, DxD_steers_less_2_yr','literature','henn2023','Method: sections 2.2 and 2.3, p. 3 (ICBF slaughter age and weight). Value: mean of the yearly gains of 2012-2020, as in the livestock_generation database, commit c0fb7c4 (2023-07-26)','none (Animals!W is a drop-down list)','The paper prints no table of gains; its author confirmed the values and supplied the yearly gains of 2006-2020 (2026-12-15). NID 2026 Annex 3.3 Table 5.13: 0.82 kg a day in 2020, one value for all breed groups','Henn et al. 2023 (method) and its author''s yearly gains, 2012-2020 mean; NID 2026 Annex 3.3 Table 5.13','2026-12-15','differs from inventory');
INSERT INTO "column_metadata" VALUES('animal_features_database','DxB_heifers_less_2_yr_weight_gain','kg day-1','liveweight gain, DxB_heifers_less_2_yr','literature','henn2023','Method: sections 2.2 and 2.3, p. 3 (ICBF slaughter age and weight). Value: mean of the yearly gains of 2012-2020, as in the livestock_generation database, commit c0fb7c4 (2023-07-26)','none (Animals!W is a drop-down list)','The paper prints no table of gains; its author confirmed the values and supplied the yearly gains of 2006-2020 (2026-12-15). NID 2026 Annex 3.3 Table 5.13: 0.74 kg a day in 2020, one value for all breed groups','Henn et al. 2023 (method) and its author''s yearly gains, 2012-2020 mean; NID 2026 Annex 3.3 Table 5.13','2026-12-15','differs from inventory');
INSERT INTO "column_metadata" VALUES('animal_features_database','DxB_steers_less_2_yr_weight_gain','kg day-1','liveweight gain, DxB_steers_less_2_yr','literature','henn2023','Method: sections 2.2 and 2.3, p. 3 (ICBF slaughter age and weight). Value: mean of the yearly gains of 2012-2020, as in the livestock_generation database, commit c0fb7c4 (2023-07-26)','none (Animals!W is a drop-down list)','The paper prints no table of gains; its author confirmed the values and supplied the yearly gains of 2006-2020 (2026-12-15). NID 2026 Annex 3.3 Table 5.13: 0.82 kg a day in 2020, one value for all breed groups','Henn et al. 2023 (method) and its author''s yearly gains, 2012-2020 mean; NID 2026 Annex 3.3 Table 5.13','2026-12-15','differs from inventory');
INSERT INTO "column_metadata" VALUES('animal_features_database','BxB_heifers_less_2_yr_weight_gain','kg day-1','liveweight gain, BxB_heifers_less_2_yr','literature','henn2023','Method: sections 2.2 and 2.3, p. 3 (ICBF slaughter age and weight). Value: mean of the yearly gains of 2012-2020, as in the livestock_generation database, commit c0fb7c4 (2023-07-26)','none (Animals!W is a drop-down list)','The paper prints no table of gains; its author confirmed the values and supplied the yearly gains of 2006-2020 (2026-12-15). NID 2026 Annex 3.3 Table 5.13: 0.74 kg a day in 2020, one value for all breed groups','Henn et al. 2023 (method) and its author''s yearly gains, 2012-2020 mean; NID 2026 Annex 3.3 Table 5.13','2026-12-15','differs from inventory');
INSERT INTO "column_metadata" VALUES('animal_features_database','BxB_steers_less_2_yr_weight_gain','kg day-1','liveweight gain, BxB_steers_less_2_yr','literature','henn2023','Method: sections 2.2 and 2.3, p. 3 (ICBF slaughter age and weight). Value: mean of the yearly gains of 2012-2020, as in the livestock_generation database, commit c0fb7c4 (2023-07-26)','none (Animals!W is a drop-down list)','The paper prints no table of gains; its author confirmed the values and supplied the yearly gains of 2006-2020 (2026-12-15). NID 2026 Annex 3.3 Table 5.13: 0.82 kg a day in 2020, one value for all breed groups','Henn et al. 2023 (method) and its author''s yearly gains, 2012-2020 mean; NID 2026 Annex 3.3 Table 5.13','2026-12-15','differs from inventory');
INSERT INTO "column_metadata" VALUES('animal_features_database','DxD_heifers_more_2_yr_weight_gain','kg day-1','liveweight gain, DxD_heifers_more_2_yr','literature','henn2023','Method: sections 2.2 and 2.3, p. 3 (ICBF slaughter age and weight). Value: mean of the yearly gains of 2012-2020, as in the livestock_generation database, commit c0fb7c4 (2023-07-26)','none (Animals!W is a drop-down list)','The paper prints no table of gains; its author confirmed the values and supplied the yearly gains of 2006-2020 (2026-12-15). Over 2 years: the gain is spread over a full year, although most animals are slaughtered part way through it. NID 2026 Annex 3.3 Table 5.13: 0.67 kg a day in 2020, one value for all breed groups','Henn et al. 2023 (method) and its author''s yearly gains, 2012-2020 mean; NID 2026 Annex 3.3 Table 5.13','2026-12-15','differs from inventory');
INSERT INTO "column_metadata" VALUES('animal_features_database','DxD_steers_more_2_yr_weight_gain','kg day-1','liveweight gain, DxD_steers_more_2_yr','literature','henn2023','Method: sections 2.2 and 2.3, p. 3 (ICBF slaughter age and weight). Value: mean of the yearly gains of 2012-2020, as in the livestock_generation database, commit c0fb7c4 (2023-07-26)','none (Animals!W is a drop-down list)','The paper prints no table of gains; its author confirmed the values and supplied the yearly gains of 2006-2020 (2026-12-15). Over 2 years: the gain is spread over a full year, although most animals are slaughtered part way through it. NID 2026 Annex 3.3 Table 5.13: 0.77 kg a day in 2020, one value for all breed groups','Henn et al. 2023 (method) and its author''s yearly gains, 2012-2020 mean; NID 2026 Annex 3.3 Table 5.13','2026-12-15','differs from inventory');
INSERT INTO "column_metadata" VALUES('animal_features_database','DxB_heifers_more_2_yr_weight_gain','kg day-1','liveweight gain, DxB_heifers_more_2_yr','literature','henn2023','Method: sections 2.2 and 2.3, p. 3 (ICBF slaughter age and weight). Value: mean of the yearly gains of 2012-2020, as in the livestock_generation database, commit c0fb7c4 (2023-07-26)','none (Animals!W is a drop-down list)','The paper prints no table of gains; its author confirmed the values and supplied the yearly gains of 2006-2020 (2026-12-15). Over 2 years: the gain is spread over a full year, although most animals are slaughtered part way through it. NID 2026 Annex 3.3 Table 5.13: 0.67 kg a day in 2020, one value for all breed groups','Henn et al. 2023 (method) and its author''s yearly gains, 2012-2020 mean; NID 2026 Annex 3.3 Table 5.13','2026-12-15','differs from inventory');
INSERT INTO "column_metadata" VALUES('animal_features_database','DxB_steers_more_2_yr_weight_gain','kg day-1','liveweight gain, DxB_steers_more_2_yr','literature','henn2023','Method: sections 2.2 and 2.3, p. 3 (ICBF slaughter age and weight). Value: mean of the yearly gains of 2012-2020, as in the livestock_generation database, commit c0fb7c4 (2023-07-26)','none (Animals!W is a drop-down list)','The paper prints no table of gains; its author confirmed the values and supplied the yearly gains of 2006-2020 (2026-12-15). Over 2 years: the gain is spread over a full year, although most animals are slaughtered part way through it. NID 2026 Annex 3.3 Table 5.13: 0.77 kg a day in 2020, one value for all breed groups','Henn et al. 2023 (method) and its author''s yearly gains, 2012-2020 mean; NID 2026 Annex 3.3 Table 5.13','2026-12-15','differs from inventory');
INSERT INTO "column_metadata" VALUES('animal_features_database','BxB_heifers_more_2_yr_weight_gain','kg day-1','liveweight gain, BxB_heifers_more_2_yr','literature','henn2023','Method: sections 2.2 and 2.3, p. 3 (ICBF slaughter age and weight). Value: mean of the yearly gains of 2012-2020, as in the livestock_generation database, commit c0fb7c4 (2023-07-26)','none (Animals!W is a drop-down list)','The paper prints no table of gains; its author confirmed the values and supplied the yearly gains of 2006-2020 (2026-12-15). Over 2 years: the gain is spread over a full year, although most animals are slaughtered part way through it. NID 2026 Annex 3.3 Table 5.13: 0.67 kg a day in 2020, one value for all breed groups','Henn et al. 2023 (method) and its author''s yearly gains, 2012-2020 mean; NID 2026 Annex 3.3 Table 5.13','2026-12-15','differs from inventory');
INSERT INTO "column_metadata" VALUES('animal_features_database','BxB_steers_more_2_yr_weight_gain','kg day-1','liveweight gain, BxB_steers_more_2_yr','literature','henn2023','Method: sections 2.2 and 2.3, p. 3 (ICBF slaughter age and weight). Value: mean of the yearly gains of 2012-2020, as in the livestock_generation database, commit c0fb7c4 (2023-07-26)','none (Animals!W is a drop-down list)','The paper prints no table of gains; its author confirmed the values and supplied the yearly gains of 2006-2020 (2026-12-15). Over 2 years: the gain is spread over a full year, although most animals are slaughtered part way through it. NID 2026 Annex 3.3 Table 5.13: 0.77 kg a day in 2020, one value for all breed groups','Henn et al. 2023 (method) and its author''s yearly gains, 2012-2020 mean; NID 2026 Annex 3.3 Table 5.13','2026-12-15','differs from inventory');
INSERT INTO "column_metadata" VALUES('animal_features_database','bulls_weight_gain','kg day-1','liveweight gain, bulls','literature','henn2023','p. 5 (adults keep a constant weight)','none (Animals!W is a drop-down list)','','Henn et al. 2023, p. 5','2026-12-27','current');
INSERT INTO "column_metadata" VALUES('animal_features_database','milk_protein_percent_dairy_cows','% of milk','dairy cows'' milk protein content, default when the input has no milk_protein value (Eq 10.33)','inventory','nir2024_annex33','Table 3.3.J(ii) "Protein Content (%)", 2020 (sheet "3.3.J Energy metabolism", row 15)','none','Published as a fraction (0.03551998071359691); stored x 100. NID 2026 cites the CSO for milk protein (p. 366). Also the default of any other cohort given milk','NID 2026 Annex 3.3 Table 3.3.J (ii), 2020 (same value)','2026-12-17','current');
INSERT INTO "column_metadata" VALUES('animal_features_database','milk_protein_percent_suckler_cows','% of milk','suckler cows'' milk protein content, default when the input has no milk_protein value (Eq 10.33)','literature','omara2006','Section 3.1, PDF p. 20 (after INRA 1989 and AFRC 1993); constant through the year','none','Until 2026-12-17 the dairy value was used','O''Mara 2006, the method NID 2026 cites for cattle energy (p. 168)','2026-12-17','current');
INSERT INTO "column_metadata" VALUES('animal_features_database','milk_fat_percent_dairy_cows','% of milk','dairy cows'' milk fat content, default when the input has no milk_fat value, in net energy for lactation (Eq 10.8)','inventory','nid2026','Annex 3.3 Table 3.3.J (ii) "Fat Content (%)", 2020 (sheet "3.3.J Energy metabolism", row 14)','none','Published as a fraction (0.04200050626808101); stored x 100. By year: 4.14% in 2018, 4.28% in 2022, 4.36% in 2024. Until 2026-12-17: 3.5% (Farm LCA workbook Milking_cows!K4, no source). Also the default of any other cohort given milk','NID 2026 Annex 3.3 Table 3.3.J (ii), 2020; NIR 2024 Annex 3.3 (same value)','2026-12-17','current');
INSERT INTO "column_metadata" VALUES('animal_features_database','milk_fat_percent_suckler_cows','% of milk','suckler cows'' milk fat content, default when the input has no milk_fat value, in net energy for lactation (Eq 10.8)','literature','omara2006','Section 3.1, PDF p. 20 (after INRA 1989 and AFRC 1993); constant through the year','none','Until 2026-12-17: 3.5%, as for dairy cows','O''Mara 2006, the method NID 2026 cites for cattle energy (p. 168)','2026-12-17','current');
INSERT INTO "column_metadata" VALUES('grass_database','grass_genus','','grass type key','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('grass_database','forage_dry_matter_digestibility','% of DM','forage dry matter digestibility','row','','see row_sources','REFS!X-Y','','','','');
INSERT INTO "column_metadata" VALUES('grass_database','crude_protein','% of DM','forage crude protein','row','','see row_sources','REFS!AA-AB','','','','');
INSERT INTO "column_metadata" VALUES('grass_database','gross_energy','MJ (kg DM)-1','forage gross energy','row','','see row_sources','','','','','');
INSERT INTO "column_metadata" VALUES('concentrate_database','con_type','','feed type key','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('concentrate_database','con_dry_matter_digestibility','% as fed','dry matter content of the feed, % as fed (the column name says digestibility; it is not): turns kg fed into kg dry matter in Energy.gross_energy_from_concentrate','row','','see row_sources','','Report Q11, dossier G2: until 0.4.0 GrassFeed also read it as a digestibility','','','');
INSERT INTO "column_metadata" VALUES('concentrate_database','con_digestible_energy','% of GE','digestible share of the feed''s gross energy: the energy balance takes GE x this from the requirement, and forage supplies the rest (workbook Milking_cows!N4)','row','','see row_sources','','','','','');
INSERT INTO "column_metadata" VALUES('concentrate_database','con_crude_protein','% of DM','crude protein','row','','see row_sources','','Of dry matter. For cattle with con_type ''concentrate'' the protein comes from concentrate_by_cohort since 0.4.0; this column is read for every other con_type','','','');
INSERT INTO "column_metadata" VALUES('concentrate_database','gross_energy_mje_dry_matter','MJ (kg DM)-1','gross energy','row','','see row_sources','','','','','');
INSERT INTO "column_metadata" VALUES('concentrate_database','con_co2_e','kg CO2e kg-1','upstream emissions of the feed','row','','see row_sources','','','','','');
INSERT INTO "column_metadata" VALUES('concentrate_database','con_po4_e','kg PO4e kg-1','upstream eutrophication of the feed','row','','see row_sources','','','','','');
INSERT INTO "column_metadata" VALUES('upstream_database','upstream_type','','upstream input key','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('upstream_database','upstream_fu','','functional unit','row','','see row_sources','REFS!K','','','','');
INSERT INTO "column_metadata" VALUES('upstream_database','upstream_kg_co2e','kg CO2e per FU','climate change','row','','see row_sources','REFS!L','','','','');
INSERT INTO "column_metadata" VALUES('upstream_database','upstream_kg_po4e','kg PO4e per FU','eutrophication','row','','see row_sources','REFS!M','','','','');
INSERT INTO "column_metadata" VALUES('upstream_database','upstream_kg_so2e','kg SO2e per FU','acidification','row','','see row_sources','REFS!N','','','','');
INSERT INTO "column_metadata" VALUES('upstream_database','upstream_mje','MJ per FU','primary energy','row','','see row_sources','REFS!O','','','','');
INSERT INTO "column_metadata" VALUES('upstream_database','upstream_kg_sbe','kg Sb eq per FU','abiotic resource depletion','row','','see row_sources','REFS!P','','','','');
INSERT INTO "column_metadata" VALUES('characterisation_factors_cml','method','','characterisation method','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('characterisation_factors_cml','category','','impact category','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('characterisation_factors_cml','flow','','emission (ammonia, nitrogen, phosphorus)','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('characterisation_factors_cml','compartment','','where it is emitted (air, water)','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('characterisation_factors_cml','location','','country the factor is for, or ''default'' where the method gives no country value','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('characterisation_factors_cml','unit','','unit of the factor, per kg of the flow','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('characterisation_factors_cml','value','','the characterisation factor (source per row)','row','','','','','','','');
INSERT INTO "column_metadata" VALUES('characterisation_factors_cml','status','','provenance status of the row','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('characterisation_factors_cml','source_id','','source of the row (sources table)','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('characterisation_factors_cml','reference','','table, page or file of the source','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('characterisation_factors_cml','note','','note','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('characterisation_factors_ef31','method','','characterisation method','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('characterisation_factors_ef31','category','','impact category','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('characterisation_factors_ef31','flow','','emission (ammonia, nitrogen, phosphorus)','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('characterisation_factors_ef31','compartment','','where it is emitted (air, water)','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('characterisation_factors_ef31','location','','country the factor is for, or ''default'' where the method gives no country value','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('characterisation_factors_ef31','unit','','unit of the factor, per kg of the flow','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('characterisation_factors_ef31','value','','the characterisation factor (source per row)','row','','','','','','','');
INSERT INTO "column_metadata" VALUES('characterisation_factors_ef31','status','','provenance status of the row','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('characterisation_factors_ef31','source_id','','source of the row (sources table)','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('characterisation_factors_ef31','reference','','table, page or file of the source','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('characterisation_factors_ef31','note','','note','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('volatile_solids_feeds','ef_country','','country','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('volatile_solids_feeds','feed','','silage, concentrate or grass','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('volatile_solids_feeds','animal_group','','dairy_cows, suckler_cows or other_cattle (every other cohort)','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('volatile_solids_feeds','gross_energy','MJ (kg DM)-1','gross energy of the feed (source per row)','row','','','','','','','');
INSERT INTO "column_metadata" VALUES('volatile_solids_feeds','organic_matter','kg (kg DM)-1','organic matter content of the feed (source per row)','row','','','','','','','');
INSERT INTO "column_metadata" VALUES('volatile_solids_feeds','organic_matter_digestibility','fraction','share of the organic matter that is digested (source per row)','row','','','','','','','');
INSERT INTO "column_metadata" VALUES('volatile_solids_feeds','status','','provenance status of the row','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('volatile_solids_feeds','source_id','','source of the row (sources table)','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('volatile_solids_feeds','reference','','table or page of the source','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('volatile_solids_feeds','note','','note','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('methane_conversion_factors','ef_country','','country','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('methane_conversion_factors','animal_group','','dairy_cows or other_cattle (every other cohort, suckler cows included)','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('methane_conversion_factors','milk_level','','low, medium or high for dairy cows; any for other cattle','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('methane_conversion_factors','diet','','diet of the row; any where milk yield alone decides','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('methane_conversion_factors','milk_from','kg milk cow-1 yr-1','lower milk limit of the row (source per row)','row','','','','','','','');
INSERT INTO "column_metadata" VALUES('methane_conversion_factors','milk_to','kg milk cow-1 yr-1','upper milk limit of the row (source per row)','row','','','','','','','');
INSERT INTO "column_metadata" VALUES('methane_conversion_factors','feed_digestibility','% of GE','digestible energy of the diet, as printed (source per row)','row','','','','','','','');
INSERT INTO "column_metadata" VALUES('methane_conversion_factors','neutral_detergent_fibre','% of dry matter','fibre content of the diet, as printed (source per row)','row','','','','','','','');
INSERT INTO "column_metadata" VALUES('methane_conversion_factors','methane_conversion_factor','fraction of GE','Ym, share of feed energy lost as enteric CH4 (source per row; uncertainty +/- 20%)','row','','','','','','','');
INSERT INTO "column_metadata" VALUES('methane_conversion_factors','is_default','','1: used unless another diet is asked for','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('methane_conversion_factors','status','','provenance status of the row','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('methane_conversion_factors','source_id','','source of the row (sources table)','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('methane_conversion_factors','reference','','table or page of the source','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('methane_conversion_factors','note','','note','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('manure_storage_n2o_factors','ef_country','','country','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('manure_storage_n2o_factors','mm_storage','','manure store, as named in the input column mm_storage','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('manure_storage_n2o_factors','cohort','','cohort, as named in the input column cohort; all where the factor is the same for every animal','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('manure_storage_n2o_factors','ef_n2o_direct_storage','kg N2O-N (kg N excreted into the store)-1','EF3, direct N2O from stored manure (source per row; uncertainty a factor of 2)','row','','','','','','','');
INSERT INTO "column_metadata" VALUES('manure_storage_n2o_factors','pit_share','fraction of stored N','share in a slatted pit (cattle_nid_default only; source per row)','row','','','','','','','');
INSERT INTO "column_metadata" VALUES('manure_storage_n2o_factors','deep_bedding_share','fraction of stored N','share in deep bedding (cattle_nid_default only; source per row)','row','','','','','','','');
INSERT INTO "column_metadata" VALUES('manure_storage_n2o_factors','is_selectable','','1: can be named in mm_storage; 0: listed for reference','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('manure_storage_n2o_factors','status','','provenance status of the row','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('manure_storage_n2o_factors','source_id','','source of the row (sources table)','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('manure_storage_n2o_factors','reference','','table or page of the source','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('manure_storage_n2o_factors','note','','note','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('manure_storage_nh3_factors','ef_country','','country','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('manure_storage_nh3_factors','mm_storage','','manure store, as named in the input column mm_storage','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('manure_storage_nh3_factors','cohort','','cohort, as named in the input column cohort; all where no row names the cohort','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('manure_storage_nh3_factors','ef_nh3_housing','kg NH3-N (kg TAN)-1','NH3 lost in the house, from the ammoniacal N excreted there (source per row)','row','','','','','','','');
INSERT INTO "column_metadata" VALUES('manure_storage_nh3_factors','ef_nh3_storage','kg NH3-N (kg TAN)-1','NH3 lost in the store, from the ammoniacal N entering it (source per row)','row','','','','','','','');
INSERT INTO "column_metadata" VALUES('manure_storage_nh3_factors','slurry_share','fraction of stored N','share kept as slurry (cattle_nid_default only; source per row)','row','','','','','','','');
INSERT INTO "column_metadata" VALUES('manure_storage_nh3_factors','deep_bedding_share','fraction of stored N','share in deep bedding (cattle_nid_default only; source per row)','row','','','','','','','');
INSERT INTO "column_metadata" VALUES('manure_storage_nh3_factors','status','','provenance status of the row','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('manure_storage_nh3_factors','source_id','','source of the row (sources table)','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('manure_storage_nh3_factors','reference','','table or page of the source','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('manure_storage_nh3_factors','note','','note','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('manure_store_names','old_name','','store name used before 0.4.0, still accepted in mm_storage with a DeprecationWarning','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('manure_store_names','new_name','','the name that replaces it; the factors are held under this name only','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('manure_store_names','note','','note','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('manure_spreading_nh3_factors','ef_country','','country','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('manure_spreading_nh3_factors','daily_spreading','','spreading method, as named in the input column daily_spreading','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('manure_spreading_nh3_factors','cohort','','cohort, as named in the input column cohort; all where no row names the cohort','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('manure_spreading_nh3_factors','ef_nh3_spreading','kg NH3-N (kg TAN)-1','NH3 lost when manure is spread, from the ammoniacal N in it (source per row)','row','','','','','','','');
INSERT INTO "column_metadata" VALUES('manure_spreading_nh3_factors','slurry_share','fraction of stored N','share spread as slurry (cattle_nid_default only; source per row)','row','','','','','','','');
INSERT INTO "column_metadata" VALUES('manure_spreading_nh3_factors','solid_share','fraction of stored N','share spread as solid manure (cattle_nid_default only; source per row)','row','','','','','','','');
INSERT INTO "column_metadata" VALUES('manure_spreading_nh3_factors','status','','provenance status of the row','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('manure_spreading_nh3_factors','source_id','','source of the row (sources table)','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('manure_spreading_nh3_factors','reference','','table or page of the source','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('manure_spreading_nh3_factors','note','','note','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('feed_nutrition','ef_country','','country','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('feed_nutrition','feed','','feed; the silages are the names accepted in the input column silage','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('feed_nutrition','feed_group','','forage (Teagasc: forages, roots and wet by-product feeds) or concentrate_ingredient','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('feed_nutrition','crude_protein','% of DM','crude protein (source per row)','row','','','','Read for grazed_grass and the silages only, in N intake (Eq 10.32). The other feeds are held for later use; con_type reads concentrate_database','Teagasc PDF, pp. 1-2 (text and page image)','2026-12-17','current');
INSERT INTO "column_metadata" VALUES('feed_nutrition','ufl','UFL (kg DM)-1','feed energy for milk (source per row)','row','','','','Not used in the calculations','Teagasc PDF, pp. 1-2 (text and page image)','2026-12-17','current');
INSERT INTO "column_metadata" VALUES('feed_nutrition','ufv','UFV (kg DM)-1','feed energy for intensive beef (source per row)','row','','','','Not used in the calculations. Blank where Teagasc gives none','Teagasc PDF, pp. 1-2 (text and page image)','2026-12-17','current');
INSERT INTO "column_metadata" VALUES('feed_nutrition','pdi','g (kg DM)-1','absorbed protein (source per row)','row','','','','Not used in the calculations','Teagasc PDF, pp. 1-2 (text and page image)','2026-12-17','current');
INSERT INTO "column_metadata" VALUES('feed_nutrition','neutral_detergent_fibre','% of DM','neutral detergent fibre (source per row)','row','','','','Not used in the calculations','Teagasc PDF, pp. 1-2 (text and page image)','2026-12-17','current');
INSERT INTO "column_metadata" VALUES('feed_nutrition','is_silage','','1 where the feed can be named in the input column silage','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('feed_nutrition','is_default_silage','','1 for the silage used when the input is missing or blank','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('feed_nutrition','grazed_as_forage','','the forage type (input column forage) that is grazed as this feed','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('feed_nutrition','status','','provenance status of the row','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('feed_nutrition','source_id','','source of the row (sources table)','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('feed_nutrition','reference','','page and name of the feed in the source','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('feed_nutrition','note','','note','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('concentrate_by_cohort','ef_country','','country','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('concentrate_by_cohort','cohort','','cattle cohort','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('concentrate_by_cohort','concentrate','','dairy_concentrate or beef_concentrate: the concentrate the cohort eats when the input con_type is ''concentrate''','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('concentrate_by_cohort','crude_protein_as_fed','% of feed as fed','crude protein as the source gives it (source per row)','row','','','','','','','');
INSERT INTO "column_metadata" VALUES('concentrate_by_cohort','dry_matter_share','fraction','dry matter of the concentrate, used to turn the protein as fed into % of dry matter; the same as con_dry_matter_digestibility of ''concentrate'' (85), which turns kg fed into dry matter','row','','','','','','','');
INSERT INTO "column_metadata" VALUES('concentrate_by_cohort','crude_protein','% of DM','crude protein of dry matter = crude_protein_as_fed / dry_matter_share, rounded to 0.1; read in N intake (Eq 10.32) when con_type is ''concentrate''','row','','','','','','','');
INSERT INTO "column_metadata" VALUES('concentrate_by_cohort','status','','provenance status of the row','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('concentrate_by_cohort','source_id','','source of the row (sources table)','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('concentrate_by_cohort','reference','','table, year and basis in the source','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('concentrate_by_cohort','note','','note','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('p_excretion_by_cohort','ef_country','','country','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('p_excretion_by_cohort','cohort','','cattle cohort','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('p_excretion_by_cohort','milk_yield_min','kg milk year-1','dairy band: lowest milk yield of the band (blank: none)','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('p_excretion_by_cohort','milk_yield_max','kg milk year-1','dairy band: highest milk yield of the band (blank: none). On a boundary the band 4,500-6,500 applies','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('p_excretion_by_cohort','p_excreted','kg P head-1 year-1','phosphorus excreted (elemental P) per head per year (source per row)','row','','','','Replaces N excreted x 1.8/5 since 0.4.0 (that ratio is P2O5 per N, but was used as P). Split between pasture and the field by time outdoors and indoors; P is not lost in the house or store','S.I. 42/2025 PDF, Table 6 (text)','2026-12-18','current');
INSERT INTO "column_metadata" VALUES('p_excretion_by_cohort','status','','provenance status of the row','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('p_excretion_by_cohort','source_id','','source of the row (sources table)','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('p_excretion_by_cohort','reference','','article, table and line of the source','key','','','','','','','');
INSERT INTO "column_metadata" VALUES('p_excretion_by_cohort','note','','note','key','','','','','','','');
CREATE TABLE "concentrate_by_cohort" (
	"ef_country"	TEXT,
	"cohort"	TEXT,
	"concentrate"	TEXT,
	"crude_protein_as_fed"	REAL,
	"dry_matter_share"	REAL,
	"crude_protein"	REAL,
	"status"	TEXT,
	"source_id"	TEXT,
	"reference"	TEXT,
	"note"	TEXT
);
INSERT INTO "concentrate_by_cohort" VALUES('ireland','dairy_cows','dairy_concentrate',16.1,0.85,18.9,'inventory','nid2026','Annex 3.3 Table 3.3.J (i), concentrate crude protein, 2020; as fed (teagasc_concentrate_protein, pp. 1-2)','Dairy cows and dairy-bred replacement heifers (owner, 2026-12-18). The inventory uses this figure for all cattle');
INSERT INTO "concentrate_by_cohort" VALUES('ireland','suckler_cows','beef_concentrate',15.1,0.85,17.8,'literature','igfa_ration_protein','Average crude protein of beef rations, as fed, 2023 and 2024','Beef cattle, dairy-bred bull calves included: they go to beef (owner, 2026-12-18). Differs from the inventory, which uses the dairy figure for all cattle; no beef figure for 2020');
INSERT INTO "concentrate_by_cohort" VALUES('ireland','bulls','beef_concentrate',15.1,0.85,17.8,'literature','igfa_ration_protein','Average crude protein of beef rations, as fed, 2023 and 2024','Beef cattle, dairy-bred bull calves included: they go to beef (owner, 2026-12-18). Differs from the inventory, which uses the dairy figure for all cattle; no beef figure for 2020');
INSERT INTO "concentrate_by_cohort" VALUES('ireland','DxD_calves_m','beef_concentrate',15.1,0.85,17.8,'literature','igfa_ration_protein','Average crude protein of beef rations, as fed, 2023 and 2024','Beef cattle, dairy-bred bull calves included: they go to beef (owner, 2026-12-18). Differs from the inventory, which uses the dairy figure for all cattle; no beef figure for 2020');
INSERT INTO "concentrate_by_cohort" VALUES('ireland','DxD_calves_f','dairy_concentrate',16.1,0.85,18.9,'inventory','nid2026','Annex 3.3 Table 3.3.J (i), concentrate crude protein, 2020; as fed (teagasc_concentrate_protein, pp. 1-2)','Dairy cows and dairy-bred replacement heifers (owner, 2026-12-18). The inventory uses this figure for all cattle');
INSERT INTO "concentrate_by_cohort" VALUES('ireland','DxB_calves_m','beef_concentrate',15.1,0.85,17.8,'literature','igfa_ration_protein','Average crude protein of beef rations, as fed, 2023 and 2024','Beef cattle, dairy-bred bull calves included: they go to beef (owner, 2026-12-18). Differs from the inventory, which uses the dairy figure for all cattle; no beef figure for 2020');
INSERT INTO "concentrate_by_cohort" VALUES('ireland','DxB_calves_f','beef_concentrate',15.1,0.85,17.8,'literature','igfa_ration_protein','Average crude protein of beef rations, as fed, 2023 and 2024','Beef cattle, dairy-bred bull calves included: they go to beef (owner, 2026-12-18). Differs from the inventory, which uses the dairy figure for all cattle; no beef figure for 2020');
INSERT INTO "concentrate_by_cohort" VALUES('ireland','BxB_calves_m','beef_concentrate',15.1,0.85,17.8,'literature','igfa_ration_protein','Average crude protein of beef rations, as fed, 2023 and 2024','Beef cattle, dairy-bred bull calves included: they go to beef (owner, 2026-12-18). Differs from the inventory, which uses the dairy figure for all cattle; no beef figure for 2020');
INSERT INTO "concentrate_by_cohort" VALUES('ireland','BxB_calves_f','beef_concentrate',15.1,0.85,17.8,'literature','igfa_ration_protein','Average crude protein of beef rations, as fed, 2023 and 2024','Beef cattle, dairy-bred bull calves included: they go to beef (owner, 2026-12-18). Differs from the inventory, which uses the dairy figure for all cattle; no beef figure for 2020');
INSERT INTO "concentrate_by_cohort" VALUES('ireland','DxD_heifers_less_2_yr','dairy_concentrate',16.1,0.85,18.9,'inventory','nid2026','Annex 3.3 Table 3.3.J (i), concentrate crude protein, 2020; as fed (teagasc_concentrate_protein, pp. 1-2)','Dairy cows and dairy-bred replacement heifers (owner, 2026-12-18). The inventory uses this figure for all cattle');
INSERT INTO "concentrate_by_cohort" VALUES('ireland','DxD_heifers_more_2_yr','dairy_concentrate',16.1,0.85,18.9,'inventory','nid2026','Annex 3.3 Table 3.3.J (i), concentrate crude protein, 2020; as fed (teagasc_concentrate_protein, pp. 1-2)','Dairy cows and dairy-bred replacement heifers (owner, 2026-12-18). The inventory uses this figure for all cattle');
INSERT INTO "concentrate_by_cohort" VALUES('ireland','DxD_steers_less_2_yr','beef_concentrate',15.1,0.85,17.8,'literature','igfa_ration_protein','Average crude protein of beef rations, as fed, 2023 and 2024','Beef cattle, dairy-bred bull calves included: they go to beef (owner, 2026-12-18). Differs from the inventory, which uses the dairy figure for all cattle; no beef figure for 2020');
INSERT INTO "concentrate_by_cohort" VALUES('ireland','DxD_steers_more_2_yr','beef_concentrate',15.1,0.85,17.8,'literature','igfa_ration_protein','Average crude protein of beef rations, as fed, 2023 and 2024','Beef cattle, dairy-bred bull calves included: they go to beef (owner, 2026-12-18). Differs from the inventory, which uses the dairy figure for all cattle; no beef figure for 2020');
INSERT INTO "concentrate_by_cohort" VALUES('ireland','DxB_heifers_less_2_yr','beef_concentrate',15.1,0.85,17.8,'literature','igfa_ration_protein','Average crude protein of beef rations, as fed, 2023 and 2024','Beef cattle, dairy-bred bull calves included: they go to beef (owner, 2026-12-18). Differs from the inventory, which uses the dairy figure for all cattle; no beef figure for 2020');
INSERT INTO "concentrate_by_cohort" VALUES('ireland','DxB_heifers_more_2_yr','beef_concentrate',15.1,0.85,17.8,'literature','igfa_ration_protein','Average crude protein of beef rations, as fed, 2023 and 2024','Beef cattle, dairy-bred bull calves included: they go to beef (owner, 2026-12-18). Differs from the inventory, which uses the dairy figure for all cattle; no beef figure for 2020');
INSERT INTO "concentrate_by_cohort" VALUES('ireland','DxB_steers_less_2_yr','beef_concentrate',15.1,0.85,17.8,'literature','igfa_ration_protein','Average crude protein of beef rations, as fed, 2023 and 2024','Beef cattle, dairy-bred bull calves included: they go to beef (owner, 2026-12-18). Differs from the inventory, which uses the dairy figure for all cattle; no beef figure for 2020');
INSERT INTO "concentrate_by_cohort" VALUES('ireland','DxB_steers_more_2_yr','beef_concentrate',15.1,0.85,17.8,'literature','igfa_ration_protein','Average crude protein of beef rations, as fed, 2023 and 2024','Beef cattle, dairy-bred bull calves included: they go to beef (owner, 2026-12-18). Differs from the inventory, which uses the dairy figure for all cattle; no beef figure for 2020');
INSERT INTO "concentrate_by_cohort" VALUES('ireland','BxB_heifers_less_2_yr','beef_concentrate',15.1,0.85,17.8,'literature','igfa_ration_protein','Average crude protein of beef rations, as fed, 2023 and 2024','Beef cattle, dairy-bred bull calves included: they go to beef (owner, 2026-12-18). Differs from the inventory, which uses the dairy figure for all cattle; no beef figure for 2020');
INSERT INTO "concentrate_by_cohort" VALUES('ireland','BxB_heifers_more_2_yr','beef_concentrate',15.1,0.85,17.8,'literature','igfa_ration_protein','Average crude protein of beef rations, as fed, 2023 and 2024','Beef cattle, dairy-bred bull calves included: they go to beef (owner, 2026-12-18). Differs from the inventory, which uses the dairy figure for all cattle; no beef figure for 2020');
INSERT INTO "concentrate_by_cohort" VALUES('ireland','BxB_steers_less_2_yr','beef_concentrate',15.1,0.85,17.8,'literature','igfa_ration_protein','Average crude protein of beef rations, as fed, 2023 and 2024','Beef cattle, dairy-bred bull calves included: they go to beef (owner, 2026-12-18). Differs from the inventory, which uses the dairy figure for all cattle; no beef figure for 2020');
INSERT INTO "concentrate_by_cohort" VALUES('ireland','BxB_steers_more_2_yr','beef_concentrate',15.1,0.85,17.8,'literature','igfa_ration_protein','Average crude protein of beef rations, as fed, 2023 and 2024','Beef cattle, dairy-bred bull calves included: they go to beef (owner, 2026-12-18). Differs from the inventory, which uses the dairy figure for all cattle; no beef figure for 2020');
CREATE TABLE "concentrate_database" (
	"con_type"	TEXT,
	"con_dry_matter_digestibility"	REAL,
	"con_digestible_energy"	REAL,
	"con_crude_protein"	REAL,
	"gross_energy_mje_dry_matter"	REAL,
	"con_co2_e"	REAL,
	"con_po4_e"	REAL
);
INSERT INTO "concentrate_database" VALUES('concentrate',85.0,80.0,13.8,18.8,0.56,0.00708);
INSERT INTO "concentrate_database" VALUES('Soybean',88.1,92.8,53.5,19.7,4.547587674,0.000402464988069694);
INSERT INTO "concentrate_database" VALUES('Maize',86.3,86.1,9.4,18.7,0.168353489,0.00148188152565454);
INSERT INTO "concentrate_database" VALUES('Polinaza',78.0,68.8,24.2,11.6,0.136722899,0.000973090381494048);
INSERT INTO "concentrate_database" VALUES('Yuca',22.5,62.6,24.9,19.9,0.26143796,0.00165);
INSERT INTO "concentrate_database" VALUES('Molasses',60.0,76.6,4.1,15.152356,0.745511946,0.0);
INSERT INTO "concentrate_database" VALUES('Hay',90.0,54.6,5.4,17.6,0.492180134,0.0071469177063879);
INSERT INTO "concentrate_database" VALUES('Citrocom',89.7,72.0,11.65,16.729724,9.5708e-07,3.27324946179182945e-11);
INSERT INTO "concentrate_database" VALUES('Pineapple',20.6,72.0,9.1,18.2,0.205691382,4.93185478839864e-05);
INSERT INTO "concentrate_database" VALUES('Silage',28.2,68.6,7.2,19.0,0.08868702,0.00202045892980944);
INSERT INTO "concentrate_database" VALUES('Semolina',89.85,68.5,14.8,20.936736,1.505706349,0.000366533939851299);
INSERT INTO "concentrate_database" VALUES('Banana',21.9,78.0,5.2,17.1,0.0,0.0);
CREATE TABLE "emissions_factors_database" (
	"ef_country"	TEXT,
	"ef_net_energy_for_maintenance_non_lactating_cow"	INTEGER,
	"ef_net_energy_for_maintenance_lactating_cow"	INTEGER,
	"ef_net_energy_for_maintenance_bulls"	INTEGER,
	"ef_feeding_situation_pasture"	INTEGER,
	"ef_feeding_situation_large_area"	INTEGER,
	"ef_feeding_situation_stall"	INTEGER,
	"ef_net_energy_for_growth_females"	INTEGER,
	"ef_net_energy_for_growth_castrates"	INTEGER,
	"ef_net_energy_for_growth_bulls"	REAL,
	"ef_net_energy_for_pregnancy"	INTEGER,
	"ef_fracGASM_total_ammonia_nitrogen_pasture_range_paddock_deposition"	INTEGER,
	"ef_cpp_pasture_range_paddock_for_dairy_and_non_dairy_direct_n2o"	INTEGER,
	"ef_direct_n2o_emissions_soils"	INTEGER,
	"ef_indirect_n2o_atmospheric_deposition_to_soils_and_water"	INTEGER,
	"ef_indirect_n2o_from_leaching_and_runoff"	INTEGER,
	"ef_mcf_liquid_tank"	INTEGER,
	"ef_mcf_solid_storage"	INTEGER,
	"ef_mcf_anaerobic_digestion"	INTEGER,
	"ef_urea"	INTEGER,
	"ef_urea_and_nbpt"	INTEGER,
	"ef_nh3_urea"	REAL,
	"ef_nh3_urea_and_nbpt"	REAL,
	"ef_frac_leach_runoff"	INTEGER,
	"ef_ammonium_nitrate"	INTEGER,
	"ef_nh3_ammonium_fertilisers"	REAL,
	"Frac_P_Leach"	INTEGER,
	"ef_urea_co2"	INTEGER,
	"ef_lime_co2"	INTEGER,
	"ef_nex_gross_energy_per_kg_dm"	REAL,
	"ef_nex_protein_to_n"	REAL,
	"ef_nex_milk_protein_to_n"	REAL,
	"ef_nex_gain_protein_intercept"	REAL,
	"ef_nex_gain_protein_neg_slope"	REAL,
	"ef_prp_n2o_cattle_urine"	REAL,
	"ef_prp_n2o_cattle_dung"	REAL,
	"ef_nex_dung_n_per_kg_dmi_dairy"	REAL,
	"ef_nex_urine_share_diet_n_slope"	REAL,
	"ef_nex_urine_share_intercept"	REAL,
	"ef_rem_constant"	REAL,
	"ef_rem_de_slope"	REAL,
	"ef_rem_de_squared"	REAL,
	"ef_rem_de_inverse"	REAL,
	"ef_reg_constant"	REAL,
	"ef_reg_de_slope"	REAL,
	"ef_reg_de_squared"	REAL,
	"ef_reg_de_inverse"	REAL,
	"ef_metabolic_weight_exponent"	REAL,
	"ef_neg_coefficient"	REAL,
	"ef_neg_gain_exponent"	REAL,
	"ef_nel_constant"	REAL,
	"ef_nel_fat_slope"	REAL,
	"ef_vs_urinary_energy_fraction"	REAL,
	"ef_vs_ash_fraction"	REAL,
	"ef_vs_gross_energy_per_kg_dm"	REAL,
	"ef_manure_b0_dairy_cows"	REAL,
	"ef_manure_b0_other_cattle"	REAL,
	"ef_mcf_pasture"	REAL,
	"ef_tan_fraction_of_n"	REAL,
	"ratio_n2_to_n2o_manure_storage"	REAL,
	"ef_p_per_n_excreted"	REAL,
	"ef_allocation_live_weight_energy"	REAL,
	"ef_allocation_milk_energy"	REAL
);
INSERT INTO "emissions_factors_database" VALUES('ireland',0.322,0.386,0.37,0.17,0.36,0,0.8,1,1.2,0.1,0.06,0.0088,0.006,0.014,0.011,0.21,0.02,0.0959,0.0025,0.004,195.0,41.925,0.1,0.014,24.0,0.03,0.2,0.12,18.8,6.25,6.38,268.0,7.03,0.012,0.0031,0.008,0.1369,0.262,1.123,4.092,1.126,25.4,1.164,5.16,1.308,37.4,0.75,22.02,1.097,1.47,0.4,0.04,0.08,18.45,0.24,0.18,0.0047,0.6,3.0,0.36,12.36,2.5);
CREATE TABLE "feed_nutrition" (
	"ef_country"	TEXT,
	"feed"	TEXT,
	"feed_group"	TEXT,
	"crude_protein"	REAL,
	"ufl"	REAL,
	"ufv"	REAL,
	"pdi"	REAL,
	"neutral_detergent_fibre"	REAL,
	"is_silage"	INTEGER,
	"is_default_silage"	INTEGER,
	"grazed_as_forage"	TEXT,
	"status"	TEXT,
	"source_id"	TEXT,
	"reference"	TEXT,
	"note"	TEXT
);
INSERT INTO "feed_nutrition" VALUES('ireland','grazed_grass','forage',18.0,1.03,1.01,103.0,35.0,0,0,'irish_grass','literature','teagasc_feeds','p. 1, Grazed grass (good quality)','Read for the forage irish_grass, time outdoors');
INSERT INTO "feed_nutrition" VALUES('ireland','grass_white_clover','forage',19.0,1.05,NULL,105.0,32.0,0,0,NULL,'literature','teagasc_feeds','p. 1, Grass-white clover','No UFV given');
INSERT INTO "feed_nutrition" VALUES('ireland','good_grass_silage','forage',14.0,0.86,0.83,77.0,45.0,1,0,NULL,'literature','teagasc_feeds','p. 1, Good Grass Silage (74 DMD+)',NULL);
INSERT INTO "feed_nutrition" VALUES('ireland','average_grass_silage','forage',12.0,0.76,0.71,66.0,50.0,1,1,NULL,'literature','teagasc_feeds','p. 1, Average Grass Silage (66-68 DMD)','Default silage, time indoors (owner, 2026-12-17). Check: 12.4% is the mean of Irish silages ensiled in 2011, at 70.3% DMD');
INSERT INTO "feed_nutrition" VALUES('ireland','maize_silage','forage',8.0,0.88,0.82,70.0,41.0,1,0,NULL,'literature','teagasc_feeds','p. 1, Maize Silage',NULL);
INSERT INTO "feed_nutrition" VALUES('ireland','red_clover_silage','forage',15.0,0.85,0.81,82.0,40.0,1,0,NULL,'literature','teagasc_feeds','p. 1, Red Clover Silage',NULL);
INSERT INTO "feed_nutrition" VALUES('ireland','whole_crop_wheat_silage','forage',9.0,0.8,0.75,76.0,55.0,1,0,NULL,'literature','teagasc_feeds','p. 1, Fermented Whole Crop Wheat Silage',NULL);
INSERT INTO "feed_nutrition" VALUES('ireland','hay','forage',10.0,0.68,0.6,75.0,66.0,0,0,NULL,'literature','teagasc_feeds','p. 1, Hay (good quality)',NULL);
INSERT INTO "feed_nutrition" VALUES('ireland','barley_straw','forage',4.0,0.45,0.35,46.0,80.0,0,0,NULL,'literature','teagasc_feeds','p. 1, Barley Straw',NULL);
INSERT INTO "feed_nutrition" VALUES('ireland','brewers_grains','forage',25.0,0.92,0.84,189.0,53.0,0,0,NULL,'literature','teagasc_feeds','p. 1, Brewers Grains',NULL);
INSERT INTO "feed_nutrition" VALUES('ireland','fodder_beet','forage',8.0,1.12,1.14,88.0,15.0,0,0,NULL,'literature','teagasc_feeds','p. 1, Fodder Beet',NULL);
INSERT INTO "feed_nutrition" VALUES('ireland','potatoes','forage',11.0,1.2,1.22,103.0,16.0,0,0,NULL,'literature','teagasc_feeds','p. 1, Potatoes',NULL);
INSERT INTO "feed_nutrition" VALUES('ireland','barley','concentrate_ingredient',11.0,1.16,1.15,103.0,17.0,0,0,NULL,'literature','teagasc_feeds','p. 2, Barley',NULL);
INSERT INTO "feed_nutrition" VALUES('ireland','feed_wheat','concentrate_ingredient',11.0,1.16,1.15,107.0,9.0,0,0,NULL,'literature','teagasc_feeds','p. 2, Feed Wheat',NULL);
INSERT INTO "feed_nutrition" VALUES('ireland','feed_oats','concentrate_ingredient',11.0,1.03,1.15,85.0,34.0,0,0,NULL,'literature','teagasc_feeds','p. 2, Feed Oats',NULL);
INSERT INTO "feed_nutrition" VALUES('ireland','cereal_rye','concentrate_ingredient',11.0,1.02,NULL,101.0,14.0,0,0,NULL,'literature','teagasc_feeds','p. 2, Cereal Rye','No UFV given');
INSERT INTO "feed_nutrition" VALUES('ireland','field_beans','concentrate_ingredient',28.0,1.18,1.18,102.0,20.0,0,0,NULL,'literature','teagasc_feeds','p. 2, Field Beans',NULL);
INSERT INTO "feed_nutrition" VALUES('ireland','maize_meal','concentrate_ingredient',10.0,1.22,1.21,120.0,13.0,0,0,NULL,'literature','teagasc_feeds','p. 2, Maize Meal',NULL);
INSERT INTO "feed_nutrition" VALUES('ireland','soybean_meal','concentrate_ingredient',55.0,1.18,1.17,270.0,6.0,0,0,NULL,'literature','teagasc_feeds','p. 2, Soybean Meal',NULL);
INSERT INTO "feed_nutrition" VALUES('ireland','rapeseed_meal','concentrate_ingredient',39.0,1.05,0.98,151.0,38.0,0,0,NULL,'literature','teagasc_feeds','p. 2, Rapeseed Meal',NULL);
INSERT INTO "feed_nutrition" VALUES('ireland','distillers_grains','concentrate_ingredient',29.0,1.16,1.13,134.0,34.0,0,0,NULL,'literature','teagasc_feeds','p. 2, Distillers'' Grains',NULL);
INSERT INTO "feed_nutrition" VALUES('ireland','maize_gluten','concentrate_ingredient',23.0,1.04,0.98,125.0,47.0,0,0,NULL,'literature','teagasc_feeds','p. 2, Maize Gluten',NULL);
INSERT INTO "feed_nutrition" VALUES('ireland','beet_pulp','concentrate_ingredient',10.0,1.14,1.04,110.0,55.0,0,0,NULL,'literature','teagasc_feeds','p. 2, Beet Pulp',NULL);
INSERT INTO "feed_nutrition" VALUES('ireland','soya_hulls','concentrate_ingredient',11.0,1.05,1.01,105.0,70.0,0,0,NULL,'literature','teagasc_feeds','p. 2, Soya Hulls',NULL);
INSERT INTO "feed_nutrition" VALUES('ireland','palm_kernel','concentrate_ingredient',16.0,0.95,0.85,140.0,80.0,0,0,NULL,'literature','teagasc_feeds','p. 2, Palm Kernel',NULL);
INSERT INTO "feed_nutrition" VALUES('ireland','wheat_feed','concentrate_ingredient',18.0,0.87,0.8,90.0,43.0,0,0,NULL,'literature','teagasc_feeds','p. 2, Wheat-Feed (pollard)',NULL);
CREATE TABLE "grass_database" (
	"grass_genus"	TEXT,
	"forage_dry_matter_digestibility"	REAL,
	"crude_protein"	REAL,
	"gross_energy"	REAL
);
INSERT INTO "grass_database" VALUES('Andropogon',60.71,9.13,NULL);
INSERT INTO "grass_database" VALUES('Avena',NULL,16.65,NULL);
INSERT INTO "grass_database" VALUES('Axonopus',66.64,8.9,18.1);
INSERT INTO "grass_database" VALUES('Brachiaria',65.5,10.17,17.6);
INSERT INTO "grass_database" VALUES('Chloris',NULL,9.9,18.3);
INSERT INTO "grass_database" VALUES('Cratyla',51.34,NULL,NULL);
INSERT INTO "grass_database" VALUES('Cynodon',67.36,12.97,18.0);
INSERT INTO "grass_database" VALUES('Dichanthium',60.44,9.8,17.9);
INSERT INTO "grass_database" VALUES('Festuca',61.69,21.9,NULL);
INSERT INTO "grass_database" VALUES('Glyricidia',64.04,NULL,NULL);
INSERT INTO "grass_database" VALUES('Hermarthria',65.6,8.24,NULL);
INSERT INTO "grass_database" VALUES('Hyparrhenia',NULL,7.05,18.9);
INSERT INTO "grass_database" VALUES('Ischaemum',65.86,9.45,NULL);
INSERT INTO "grass_database" VALUES('Leucaena',59.56,NULL,19.0);
INSERT INTO "grass_database" VALUES('Lolium',NULL,16.56,NULL);
INSERT INTO "grass_database" VALUES('Lotus',NULL,20.9,18.9);
INSERT INTO "grass_database" VALUES('Melinis',NULL,7.25,18.4);
INSERT INTO "grass_database" VALUES('Morus',63.51,NULL,18.2);
INSERT INTO "grass_database" VALUES('Panicum',62.84,8.83,18.1);
INSERT INTO "grass_database" VALUES('Paspalum',NULL,10.4,17.6);
INSERT INTO "grass_database" VALUES('Pennisetum',65.94,11.3,17.4);
INSERT INTO "grass_database" VALUES('Phalaris',57.99,17.06,17.9);
INSERT INTO "grass_database" VALUES('Secale',NULL,16.5,17.8);
INSERT INTO "grass_database" VALUES('Setaria',67.99,13.62,17.8);
INSERT INTO "grass_database" VALUES('Sorghum',61.23,12.36,18.1);
INSERT INTO "grass_database" VALUES('Stylosanthes',55.71,NULL,18.9);
INSERT INTO "grass_database" VALUES('Tiothonia',79.45,22.78,NULL);
INSERT INTO "grass_database" VALUES('Trifolium',NULL,20.58,17.6);
INSERT INTO "grass_database" VALUES('Trifolium_repens',77.3,NULL,18.3);
INSERT INTO "grass_database" VALUES('Urochoa',NULL,8.48,NULL);
INSERT INTO "grass_database" VALUES('Vicia',NULL,23.27,18.5);
INSERT INTO "grass_database" VALUES('irish_grass',70.0,18.5,18.8);
CREATE TABLE "manure_spreading_nh3_factors" (
	"ef_country"	TEXT,
	"daily_spreading"	TEXT,
	"cohort"	TEXT,
	"ef_nh3_spreading"	REAL,
	"slurry_share"	REAL,
	"solid_share"	REAL,
	"status"	TEXT,
	"source_id"	TEXT,
	"reference"	TEXT,
	"note"	TEXT
);
INSERT INTO "manure_spreading_nh3_factors" VALUES('ireland','none','all',0.0,NULL,NULL,'workbook','farm_lca_workbook','REFS!B59','No manure spread');
INSERT INTO "manure_spreading_nh3_factors" VALUES('ireland','manure','all',0.683,NULL,NULL,'inventory','iir2026','Section 5.2.1, p. 116; Annex E Table E.7','Solid manure. Was 0.68; Farm LCA workbook REFS!B63 0.683');
INSERT INTO "manure_spreading_nh3_factors" VALUES('ireland','broadcast','all',0.347503,NULL,NULL,'inventory','iir2026','Derived from section 5.2.1, p. 116, and Annex E Tables E.5 and E.7 (2020)','Splashplate. Not printed in the report: the season factors weighted by when slurry is spread: grass, summer 38.8% x 0.48438 and other seasons 58.2% x 0.26082; arable, summer 1.2% x 0.35802 and other seasons 1.8% x 0.19278. Was 0.342; Farm LCA workbook REFS!B57 0.324');
INSERT INTO "manure_spreading_nh3_factors" VALUES('ireland','trailing hose','all',0.243252,NULL,NULL,'inventory','iir2026','Derived from section 5.2.1, p. 116, and Annex E Tables E.5 and E.7 (2020)','Splashplate (row broadcast) less 30%, the reduction of Annex E Table E.5. Was 0.2268 (workbook REFS!B60)');
INSERT INTO "manure_spreading_nh3_factors" VALUES('ireland','trailing shoe','all',0.191127,NULL,NULL,'inventory','iir2026','Derived from section 5.2.1, p. 116, and Annex E Tables E.5 and E.7 (2020)','Splashplate (row broadcast) less 45%, the reduction of Annex E Table E.5.');
INSERT INTO "manure_spreading_nh3_factors" VALUES('ireland','injection','all',0.104251,NULL,NULL,'inventory','iir2026','Derived from section 5.2.1, p. 116, and Annex E Tables E.5 and E.7 (2020)','Splashplate (row broadcast) less 70%, the reduction of Annex E Table E.5. Was 0.0972 (workbook REFS!B58)');
INSERT INTO "manure_spreading_nh3_factors" VALUES('ireland','cattle_nid_default','dairy_cows',0.308086,0.954,0.046,'inventory','iir2026','Derived from section 5.2.1, p. 116, and Annex E Tables E.5 and E.7 (2020); solid shares as in manure_storage_nh3_factors','Not printed in the report. Slurry share x the 2020 mix of methods (splashplate 61.8%, trailing hose 10.8%, trailing shoe 23.5%, injection 3.9%: 0.290009) + solid share x 0.683');
INSERT INTO "manure_spreading_nh3_factors" VALUES('ireland','cattle_nid_default','suckler_cows',0.322863,0.9164,0.0836,'inventory','iir2026','Derived from section 5.2.1, p. 116, and Annex E Tables E.5 and E.7 (2020); solid shares as in manure_storage_nh3_factors','Not printed in the report. Slurry share x the 2020 mix of methods (splashplate 61.8%, trailing hose 10.8%, trailing shoe 23.5%, injection 3.9%: 0.290009) + solid share x 0.683');
INSERT INTO "manure_spreading_nh3_factors" VALUES('ireland','cattle_nid_default','bulls',0.376467,0.78,0.22,'inventory','iir2026','Derived from section 5.2.1, p. 116, and Annex E Tables E.5 and E.7 (2020); solid shares as in manure_storage_nh3_factors','Not printed in the report. Slurry share x the 2020 mix of methods (splashplate 61.8%, trailing hose 10.8%, trailing shoe 23.5%, injection 3.9%: 0.290009) + solid share x 0.683');
INSERT INTO "manure_spreading_nh3_factors" VALUES('ireland','cattle_nid_default','DxD_calves_m',0.466855,0.55,0.45,'inventory','iir2026','Derived from section 5.2.1, p. 116, and Annex E Tables E.5 and E.7 (2020); solid shares as in manure_storage_nh3_factors','Not printed in the report. Slurry share x the 2020 mix of methods (splashplate 61.8%, trailing hose 10.8%, trailing shoe 23.5%, injection 3.9%: 0.290009) + solid share x 0.683');
INSERT INTO "manure_spreading_nh3_factors" VALUES('ireland','cattle_nid_default','DxD_calves_f',0.466855,0.55,0.45,'inventory','iir2026','Derived from section 5.2.1, p. 116, and Annex E Tables E.5 and E.7 (2020); solid shares as in manure_storage_nh3_factors','Not printed in the report. Slurry share x the 2020 mix of methods (splashplate 61.8%, trailing hose 10.8%, trailing shoe 23.5%, injection 3.9%: 0.290009) + solid share x 0.683');
INSERT INTO "manure_spreading_nh3_factors" VALUES('ireland','cattle_nid_default','DxB_calves_m',0.466855,0.55,0.45,'inventory','iir2026','Derived from section 5.2.1, p. 116, and Annex E Tables E.5 and E.7 (2020); solid shares as in manure_storage_nh3_factors','Not printed in the report. Slurry share x the 2020 mix of methods (splashplate 61.8%, trailing hose 10.8%, trailing shoe 23.5%, injection 3.9%: 0.290009) + solid share x 0.683');
INSERT INTO "manure_spreading_nh3_factors" VALUES('ireland','cattle_nid_default','DxB_calves_f',0.466855,0.55,0.45,'inventory','iir2026','Derived from section 5.2.1, p. 116, and Annex E Tables E.5 and E.7 (2020); solid shares as in manure_storage_nh3_factors','Not printed in the report. Slurry share x the 2020 mix of methods (splashplate 61.8%, trailing hose 10.8%, trailing shoe 23.5%, injection 3.9%: 0.290009) + solid share x 0.683');
INSERT INTO "manure_spreading_nh3_factors" VALUES('ireland','cattle_nid_default','BxB_calves_m',0.466855,0.55,0.45,'inventory','iir2026','Derived from section 5.2.1, p. 116, and Annex E Tables E.5 and E.7 (2020); solid shares as in manure_storage_nh3_factors','Not printed in the report. Slurry share x the 2020 mix of methods (splashplate 61.8%, trailing hose 10.8%, trailing shoe 23.5%, injection 3.9%: 0.290009) + solid share x 0.683');
INSERT INTO "manure_spreading_nh3_factors" VALUES('ireland','cattle_nid_default','BxB_calves_f',0.466855,0.55,0.45,'inventory','iir2026','Derived from section 5.2.1, p. 116, and Annex E Tables E.5 and E.7 (2020); solid shares as in manure_storage_nh3_factors','Not printed in the report. Slurry share x the 2020 mix of methods (splashplate 61.8%, trailing hose 10.8%, trailing shoe 23.5%, injection 3.9%: 0.290009) + solid share x 0.683');
INSERT INTO "manure_spreading_nh3_factors" VALUES('ireland','cattle_nid_default','DxD_heifers_less_2_yr',0.345342,0.8592,0.1408,'inventory','iir2026','Derived from section 5.2.1, p. 116, and Annex E Tables E.5 and E.7 (2020); solid shares as in manure_storage_nh3_factors','Not printed in the report. Slurry share x the 2020 mix of methods (splashplate 61.8%, trailing hose 10.8%, trailing shoe 23.5%, injection 3.9%: 0.290009) + solid share x 0.683');
INSERT INTO "manure_spreading_nh3_factors" VALUES('ireland','cattle_nid_default','DxD_heifers_more_2_yr',0.345342,0.8592,0.1408,'inventory','iir2026','Derived from section 5.2.1, p. 116, and Annex E Tables E.5 and E.7 (2020); solid shares as in manure_storage_nh3_factors','Not printed in the report. Slurry share x the 2020 mix of methods (splashplate 61.8%, trailing hose 10.8%, trailing shoe 23.5%, injection 3.9%: 0.290009) + solid share x 0.683');
INSERT INTO "manure_spreading_nh3_factors" VALUES('ireland','cattle_nid_default','DxD_steers_less_2_yr',0.345342,0.8592,0.1408,'inventory','iir2026','Derived from section 5.2.1, p. 116, and Annex E Tables E.5 and E.7 (2020); solid shares as in manure_storage_nh3_factors','Not printed in the report. Slurry share x the 2020 mix of methods (splashplate 61.8%, trailing hose 10.8%, trailing shoe 23.5%, injection 3.9%: 0.290009) + solid share x 0.683');
INSERT INTO "manure_spreading_nh3_factors" VALUES('ireland','cattle_nid_default','DxD_steers_more_2_yr',0.345342,0.8592,0.1408,'inventory','iir2026','Derived from section 5.2.1, p. 116, and Annex E Tables E.5 and E.7 (2020); solid shares as in manure_storage_nh3_factors','Not printed in the report. Slurry share x the 2020 mix of methods (splashplate 61.8%, trailing hose 10.8%, trailing shoe 23.5%, injection 3.9%: 0.290009) + solid share x 0.683');
INSERT INTO "manure_spreading_nh3_factors" VALUES('ireland','cattle_nid_default','DxB_heifers_less_2_yr',0.345342,0.8592,0.1408,'inventory','iir2026','Derived from section 5.2.1, p. 116, and Annex E Tables E.5 and E.7 (2020); solid shares as in manure_storage_nh3_factors','Not printed in the report. Slurry share x the 2020 mix of methods (splashplate 61.8%, trailing hose 10.8%, trailing shoe 23.5%, injection 3.9%: 0.290009) + solid share x 0.683');
INSERT INTO "manure_spreading_nh3_factors" VALUES('ireland','cattle_nid_default','DxB_heifers_more_2_yr',0.345342,0.8592,0.1408,'inventory','iir2026','Derived from section 5.2.1, p. 116, and Annex E Tables E.5 and E.7 (2020); solid shares as in manure_storage_nh3_factors','Not printed in the report. Slurry share x the 2020 mix of methods (splashplate 61.8%, trailing hose 10.8%, trailing shoe 23.5%, injection 3.9%: 0.290009) + solid share x 0.683');
INSERT INTO "manure_spreading_nh3_factors" VALUES('ireland','cattle_nid_default','DxB_steers_less_2_yr',0.345342,0.8592,0.1408,'inventory','iir2026','Derived from section 5.2.1, p. 116, and Annex E Tables E.5 and E.7 (2020); solid shares as in manure_storage_nh3_factors','Not printed in the report. Slurry share x the 2020 mix of methods (splashplate 61.8%, trailing hose 10.8%, trailing shoe 23.5%, injection 3.9%: 0.290009) + solid share x 0.683');
INSERT INTO "manure_spreading_nh3_factors" VALUES('ireland','cattle_nid_default','DxB_steers_more_2_yr',0.345342,0.8592,0.1408,'inventory','iir2026','Derived from section 5.2.1, p. 116, and Annex E Tables E.5 and E.7 (2020); solid shares as in manure_storage_nh3_factors','Not printed in the report. Slurry share x the 2020 mix of methods (splashplate 61.8%, trailing hose 10.8%, trailing shoe 23.5%, injection 3.9%: 0.290009) + solid share x 0.683');
INSERT INTO "manure_spreading_nh3_factors" VALUES('ireland','cattle_nid_default','BxB_heifers_less_2_yr',0.345342,0.8592,0.1408,'inventory','iir2026','Derived from section 5.2.1, p. 116, and Annex E Tables E.5 and E.7 (2020); solid shares as in manure_storage_nh3_factors','Not printed in the report. Slurry share x the 2020 mix of methods (splashplate 61.8%, trailing hose 10.8%, trailing shoe 23.5%, injection 3.9%: 0.290009) + solid share x 0.683');
INSERT INTO "manure_spreading_nh3_factors" VALUES('ireland','cattle_nid_default','BxB_heifers_more_2_yr',0.345342,0.8592,0.1408,'inventory','iir2026','Derived from section 5.2.1, p. 116, and Annex E Tables E.5 and E.7 (2020); solid shares as in manure_storage_nh3_factors','Not printed in the report. Slurry share x the 2020 mix of methods (splashplate 61.8%, trailing hose 10.8%, trailing shoe 23.5%, injection 3.9%: 0.290009) + solid share x 0.683');
INSERT INTO "manure_spreading_nh3_factors" VALUES('ireland','cattle_nid_default','BxB_steers_less_2_yr',0.345342,0.8592,0.1408,'inventory','iir2026','Derived from section 5.2.1, p. 116, and Annex E Tables E.5 and E.7 (2020); solid shares as in manure_storage_nh3_factors','Not printed in the report. Slurry share x the 2020 mix of methods (splashplate 61.8%, trailing hose 10.8%, trailing shoe 23.5%, injection 3.9%: 0.290009) + solid share x 0.683');
INSERT INTO "manure_spreading_nh3_factors" VALUES('ireland','cattle_nid_default','BxB_steers_more_2_yr',0.345342,0.8592,0.1408,'inventory','iir2026','Derived from section 5.2.1, p. 116, and Annex E Tables E.5 and E.7 (2020); solid shares as in manure_storage_nh3_factors','Not printed in the report. Slurry share x the 2020 mix of methods (splashplate 61.8%, trailing hose 10.8%, trailing shoe 23.5%, injection 3.9%: 0.290009) + solid share x 0.683');
CREATE TABLE "manure_storage_n2o_factors" (
	"ef_country"	TEXT,
	"mm_storage"	TEXT,
	"cohort"	TEXT,
	"ef_n2o_direct_storage"	REAL,
	"pit_share"	REAL,
	"deep_bedding_share"	REAL,
	"is_selectable"	INTEGER,
	"status"	TEXT,
	"source_id"	TEXT,
	"reference"	TEXT,
	"note"	TEXT
);
INSERT INTO "manure_storage_n2o_factors" VALUES('ireland','tank_liquid_covered','all',0.005,NULL,NULL,1,'ipcc','ipcc2019_v4_ch10','Table 10.21 (Updated), p. 10.91','Slurry tank with a natural crust or a cover: the table gives both 0.005. Was named tank liquid. Same in IPCC 2006; Farm LCA workbook REFS!AQ34');
INSERT INTO "manure_storage_n2o_factors" VALUES('ireland','tank_liquid_uncovered','all',0.0,NULL,NULL,1,'ipcc','ipcc2019_v4_ch10','Table 10.21 (Updated), p. 10.91','Slurry tank with neither crust nor cover. Was named tank solid. Same in IPCC 2006; Farm LCA workbook REFS!AQ35');
INSERT INTO "manure_storage_n2o_factors" VALUES('ireland','pit storage','all',0.002,NULL,NULL,1,'ipcc','ipcc2019_v4_ch10','Table 10.21 (Updated), p. 10.91','Slatted pit under the animals. Same in IPCC 2006; NID 2026 p. 176');
INSERT INTO "manure_storage_n2o_factors" VALUES('ireland','deep bedding','all',0.01,NULL,NULL,1,'ipcc','ipcc2019_v4_ch10','Table 10.21 (Updated), p. 10.92','Straw and manure left under the animals, not mixed. Same in IPCC 2006; NID 2026 p. 176');
INSERT INTO "manure_storage_n2o_factors" VALUES('ireland','solid','all',0.01,NULL,NULL,1,'ipcc','ipcc2019_v4_ch10','Table 10.21 (Updated), p. 10.91','Solid storage: an uncovered heap. Was 0.005 (IPCC 2006; Farm LCA workbook REFS!AQ39)');
INSERT INTO "manure_storage_n2o_factors" VALUES('ireland','biodigester','all',0.0006,NULL,NULL,1,'ipcc','ipcc2019_v4_ch10','Table 10.21 (Updated), p. 10.91','Anaerobic digestion, mainly from stored digestate. Was 0 (IPCC 2006)');
INSERT INTO "manure_storage_n2o_factors" VALUES('ireland','solid covered or compacted','all',0.01,NULL,NULL,0,'ipcc','ipcc2019_v4_ch10','Table 10.21 (Updated), p. 10.91','Solid storage, covered or compacted. Listed for reference; cannot be chosen until it has methane and ammonia factors');
INSERT INTO "manure_storage_n2o_factors" VALUES('ireland','solid with bulking agent','all',0.005,NULL,NULL,0,'ipcc','ipcc2019_v4_ch10','Table 10.21 (Updated), p. 10.91','Solid storage, bulking agent addition. Listed for reference; cannot be chosen until it has methane and ammonia factors');
INSERT INTO "manure_storage_n2o_factors" VALUES('ireland','solid with additives','all',0.005,NULL,NULL,0,'ipcc','ipcc2019_v4_ch10','Table 10.21 (Updated), p. 10.91','Solid storage, additives. Listed for reference; cannot be chosen until it has methane and ammonia factors');
INSERT INTO "manure_storage_n2o_factors" VALUES('ireland','dry lot','all',0.02,NULL,NULL,0,'ipcc','ipcc2019_v4_ch10','Table 10.21 (Updated), p. 10.91','Dry lot. Listed for reference; cannot be chosen until it has methane and ammonia factors');
INSERT INTO "manure_storage_n2o_factors" VALUES('ireland','anaerobic lagoon','all',0.0,NULL,NULL,0,'ipcc','ipcc2019_v4_ch10','Table 10.21 (Updated), p. 10.91','Uncovered anaerobic lagoon. Listed for reference; cannot be chosen until it has methane and ammonia factors');
INSERT INTO "manure_storage_n2o_factors" VALUES('ireland','deep bedding mixed','all',0.07,NULL,NULL,0,'ipcc','ipcc2019_v4_ch10','Table 10.21 (Updated), p. 10.92','Cattle and swine deep bedding, active mixing. Listed for reference; cannot be chosen until it has methane and ammonia factors');
INSERT INTO "manure_storage_n2o_factors" VALUES('ireland','composting in vessel','all',0.006,NULL,NULL,0,'ipcc','ipcc2019_v4_ch10','Table 10.21 (Updated), p. 10.92','Composting, in-vessel. Listed for reference; cannot be chosen until it has methane and ammonia factors');
INSERT INTO "manure_storage_n2o_factors" VALUES('ireland','composting static pile','all',0.01,NULL,NULL,0,'ipcc','ipcc2019_v4_ch10','Table 10.21 (Updated), p. 10.92','Composting, static pile, forced aeration. Listed for reference; cannot be chosen until it has methane and ammonia factors');
INSERT INTO "manure_storage_n2o_factors" VALUES('ireland','composting intensive windrow','all',0.005,NULL,NULL,0,'ipcc','ipcc2019_v4_ch10','Table 10.21 (Updated), p. 10.92','Composting, intensive windrow. Listed for reference; cannot be chosen until it has methane and ammonia factors');
INSERT INTO "manure_storage_n2o_factors" VALUES('ireland','composting passive windrow','all',0.005,NULL,NULL,0,'ipcc','ipcc2019_v4_ch10','Table 10.21 (Updated), p. 10.92','Composting, passive windrow. Listed for reference; cannot be chosen until it has methane and ammonia factors');
INSERT INTO "manure_storage_n2o_factors" VALUES('ireland','aerobic treatment natural','all',0.01,NULL,NULL,0,'ipcc','ipcc2019_v4_ch10','Table 10.21 (Updated), p. 10.93','Aerobic treatment, natural aeration. Listed for reference; cannot be chosen until it has methane and ammonia factors');
INSERT INTO "manure_storage_n2o_factors" VALUES('ireland','aerobic treatment forced','all',0.005,NULL,NULL,0,'ipcc','ipcc2019_v4_ch10','Table 10.21 (Updated), p. 10.93','Aerobic treatment, forced aeration. Listed for reference; cannot be chosen until it has methane and ammonia factors');
INSERT INTO "manure_storage_n2o_factors" VALUES('ireland','daily spread','all',0.0,NULL,NULL,0,'ipcc','ipcc2019_v4_ch10','Table 10.21 (Updated), p. 10.91','Spread within 24 hours of excretion. Listed for reference; cannot be chosen until it has methane and ammonia factors');
INSERT INTO "manure_storage_n2o_factors" VALUES('ireland','cattle_nid_default','dairy_cows',0.002368,0.954,0.046,1,'inventory','nid2026','Derived from Annex 3.3 Tables 3.3.A, 3.3.E and 3.3.D.1 (2020); factors p. 176','Not printed in the NID: pit share x 0.002 + deep bedding share x 0.01, shares weighted by N excreted. Inventory group: dairy cows');
INSERT INTO "manure_storage_n2o_factors" VALUES('ireland','cattle_nid_default','suckler_cows',0.0026688,0.9164,0.0836,1,'inventory','nid2026','Derived from Annex 3.3 Tables 3.3.A, 3.3.E and 3.3.D.1 (2020); factors p. 176','Not printed in the NID: pit share x 0.002 + deep bedding share x 0.01, shares weighted by N excreted. Inventory group: suckler cows');
INSERT INTO "manure_storage_n2o_factors" VALUES('ireland','cattle_nid_default','bulls',0.00376,0.78,0.22,1,'inventory','nid2026','Derived from Annex 3.3 Tables 3.3.A, 3.3.E and 3.3.D.1 (2020); factors p. 176','Not printed in the NID: pit share x 0.002 + deep bedding share x 0.01, shares weighted by N excreted. Inventory group: bulls');
INSERT INTO "manure_storage_n2o_factors" VALUES('ireland','cattle_nid_default','DxD_calves_m',0.0056,0.55,0.45,1,'inventory','nid2026','Derived from Annex 3.3 Tables 3.3.A, 3.3.E and 3.3.D.1 (2020); factors p. 176','Not printed in the NID: pit share x 0.002 + deep bedding share x 0.01, shares weighted by N excreted. Inventory group: cattle under 1 year, male and female together');
INSERT INTO "manure_storage_n2o_factors" VALUES('ireland','cattle_nid_default','DxD_calves_f',0.0056,0.55,0.45,1,'inventory','nid2026','Derived from Annex 3.3 Tables 3.3.A, 3.3.E and 3.3.D.1 (2020); factors p. 176','Not printed in the NID: pit share x 0.002 + deep bedding share x 0.01, shares weighted by N excreted. Inventory group: cattle under 1 year, male and female together');
INSERT INTO "manure_storage_n2o_factors" VALUES('ireland','cattle_nid_default','DxB_calves_m',0.0056,0.55,0.45,1,'inventory','nid2026','Derived from Annex 3.3 Tables 3.3.A, 3.3.E and 3.3.D.1 (2020); factors p. 176','Not printed in the NID: pit share x 0.002 + deep bedding share x 0.01, shares weighted by N excreted. Inventory group: cattle under 1 year, male and female together');
INSERT INTO "manure_storage_n2o_factors" VALUES('ireland','cattle_nid_default','DxB_calves_f',0.0056,0.55,0.45,1,'inventory','nid2026','Derived from Annex 3.3 Tables 3.3.A, 3.3.E and 3.3.D.1 (2020); factors p. 176','Not printed in the NID: pit share x 0.002 + deep bedding share x 0.01, shares weighted by N excreted. Inventory group: cattle under 1 year, male and female together');
INSERT INTO "manure_storage_n2o_factors" VALUES('ireland','cattle_nid_default','BxB_calves_m',0.0056,0.55,0.45,1,'inventory','nid2026','Derived from Annex 3.3 Tables 3.3.A, 3.3.E and 3.3.D.1 (2020); factors p. 176','Not printed in the NID: pit share x 0.002 + deep bedding share x 0.01, shares weighted by N excreted. Inventory group: cattle under 1 year, male and female together');
INSERT INTO "manure_storage_n2o_factors" VALUES('ireland','cattle_nid_default','BxB_calves_f',0.0056,0.55,0.45,1,'inventory','nid2026','Derived from Annex 3.3 Tables 3.3.A, 3.3.E and 3.3.D.1 (2020); factors p. 176','Not printed in the NID: pit share x 0.002 + deep bedding share x 0.01, shares weighted by N excreted. Inventory group: cattle under 1 year, male and female together');
INSERT INTO "manure_storage_n2o_factors" VALUES('ireland','cattle_nid_default','DxD_heifers_less_2_yr',0.0031264,0.8592,0.1408,1,'inventory','nid2026','Derived from Annex 3.3 Tables 3.3.A, 3.3.E and 3.3.D.1 (2020); factors p. 176','Not printed in the NID: pit share x 0.002 + deep bedding share x 0.01, shares weighted by N excreted. Inventory group: cattle over 1 year, in-calf heifers included');
INSERT INTO "manure_storage_n2o_factors" VALUES('ireland','cattle_nid_default','DxD_heifers_more_2_yr',0.0031264,0.8592,0.1408,1,'inventory','nid2026','Derived from Annex 3.3 Tables 3.3.A, 3.3.E and 3.3.D.1 (2020); factors p. 176','Not printed in the NID: pit share x 0.002 + deep bedding share x 0.01, shares weighted by N excreted. Inventory group: cattle over 1 year, in-calf heifers included');
INSERT INTO "manure_storage_n2o_factors" VALUES('ireland','cattle_nid_default','DxD_steers_less_2_yr',0.0031264,0.8592,0.1408,1,'inventory','nid2026','Derived from Annex 3.3 Tables 3.3.A, 3.3.E and 3.3.D.1 (2020); factors p. 176','Not printed in the NID: pit share x 0.002 + deep bedding share x 0.01, shares weighted by N excreted. Inventory group: cattle over 1 year, in-calf heifers included');
INSERT INTO "manure_storage_n2o_factors" VALUES('ireland','cattle_nid_default','DxD_steers_more_2_yr',0.0031264,0.8592,0.1408,1,'inventory','nid2026','Derived from Annex 3.3 Tables 3.3.A, 3.3.E and 3.3.D.1 (2020); factors p. 176','Not printed in the NID: pit share x 0.002 + deep bedding share x 0.01, shares weighted by N excreted. Inventory group: cattle over 1 year, in-calf heifers included');
INSERT INTO "manure_storage_n2o_factors" VALUES('ireland','cattle_nid_default','DxB_heifers_less_2_yr',0.0031264,0.8592,0.1408,1,'inventory','nid2026','Derived from Annex 3.3 Tables 3.3.A, 3.3.E and 3.3.D.1 (2020); factors p. 176','Not printed in the NID: pit share x 0.002 + deep bedding share x 0.01, shares weighted by N excreted. Inventory group: cattle over 1 year, in-calf heifers included');
INSERT INTO "manure_storage_n2o_factors" VALUES('ireland','cattle_nid_default','DxB_heifers_more_2_yr',0.0031264,0.8592,0.1408,1,'inventory','nid2026','Derived from Annex 3.3 Tables 3.3.A, 3.3.E and 3.3.D.1 (2020); factors p. 176','Not printed in the NID: pit share x 0.002 + deep bedding share x 0.01, shares weighted by N excreted. Inventory group: cattle over 1 year, in-calf heifers included');
INSERT INTO "manure_storage_n2o_factors" VALUES('ireland','cattle_nid_default','DxB_steers_less_2_yr',0.0031264,0.8592,0.1408,1,'inventory','nid2026','Derived from Annex 3.3 Tables 3.3.A, 3.3.E and 3.3.D.1 (2020); factors p. 176','Not printed in the NID: pit share x 0.002 + deep bedding share x 0.01, shares weighted by N excreted. Inventory group: cattle over 1 year, in-calf heifers included');
INSERT INTO "manure_storage_n2o_factors" VALUES('ireland','cattle_nid_default','DxB_steers_more_2_yr',0.0031264,0.8592,0.1408,1,'inventory','nid2026','Derived from Annex 3.3 Tables 3.3.A, 3.3.E and 3.3.D.1 (2020); factors p. 176','Not printed in the NID: pit share x 0.002 + deep bedding share x 0.01, shares weighted by N excreted. Inventory group: cattle over 1 year, in-calf heifers included');
INSERT INTO "manure_storage_n2o_factors" VALUES('ireland','cattle_nid_default','BxB_heifers_less_2_yr',0.0031264,0.8592,0.1408,1,'inventory','nid2026','Derived from Annex 3.3 Tables 3.3.A, 3.3.E and 3.3.D.1 (2020); factors p. 176','Not printed in the NID: pit share x 0.002 + deep bedding share x 0.01, shares weighted by N excreted. Inventory group: cattle over 1 year, in-calf heifers included');
INSERT INTO "manure_storage_n2o_factors" VALUES('ireland','cattle_nid_default','BxB_heifers_more_2_yr',0.0031264,0.8592,0.1408,1,'inventory','nid2026','Derived from Annex 3.3 Tables 3.3.A, 3.3.E and 3.3.D.1 (2020); factors p. 176','Not printed in the NID: pit share x 0.002 + deep bedding share x 0.01, shares weighted by N excreted. Inventory group: cattle over 1 year, in-calf heifers included');
INSERT INTO "manure_storage_n2o_factors" VALUES('ireland','cattle_nid_default','BxB_steers_less_2_yr',0.0031264,0.8592,0.1408,1,'inventory','nid2026','Derived from Annex 3.3 Tables 3.3.A, 3.3.E and 3.3.D.1 (2020); factors p. 176','Not printed in the NID: pit share x 0.002 + deep bedding share x 0.01, shares weighted by N excreted. Inventory group: cattle over 1 year, in-calf heifers included');
INSERT INTO "manure_storage_n2o_factors" VALUES('ireland','cattle_nid_default','BxB_steers_more_2_yr',0.0031264,0.8592,0.1408,1,'inventory','nid2026','Derived from Annex 3.3 Tables 3.3.A, 3.3.E and 3.3.D.1 (2020); factors p. 176','Not printed in the NID: pit share x 0.002 + deep bedding share x 0.01, shares weighted by N excreted. Inventory group: cattle over 1 year, in-calf heifers included');
CREATE TABLE "manure_storage_nh3_factors" (
	"ef_country"	TEXT,
	"mm_storage"	TEXT,
	"cohort"	TEXT,
	"ef_nh3_housing"	REAL,
	"ef_nh3_storage"	REAL,
	"slurry_share"	REAL,
	"deep_bedding_share"	REAL,
	"status"	TEXT,
	"source_id"	TEXT,
	"reference"	TEXT,
	"note"	TEXT
);
INSERT INTO "manure_storage_nh3_factors" VALUES('ireland','tank_liquid_covered','all',0.277,0.05,NULL,NULL,'inventory','iir2026','Section 5.2.1, p. 115; Annex E Table E.7','Slurry house; covered slurry store. The store used the house value 0.277 before (C6). Farm LCA workbook REFS!F24 and AR34');
INSERT INTO "manure_storage_nh3_factors" VALUES('ireland','tank_liquid_uncovered','all',0.277,0.1,NULL,NULL,'inventory','iir2026','Section 5.2.1, p. 115; Annex E Table E.7','Slurry house; uncovered slurry store. Farm LCA workbook REFS!F24 and AR35');
INSERT INTO "manure_storage_nh3_factors" VALUES('ireland','pit storage','all',0.277,0.05,NULL,NULL,'inventory','iir2026','Section 5.2.1, p. 115; Annex E Table E.7','Slurry house; covered slurry store: the inventory assumes a crust forms under the slats. Farm LCA workbook REFS!AR38');
INSERT INTO "manure_storage_nh3_factors" VALUES('ireland','deep bedding','all',0.168,0.263,NULL,NULL,'inventory','iir2026','Section 5.2.1, p. 115; Annex E Table E.7','House on straw; the straw manure counts as a solid store');
INSERT INTO "manure_storage_nh3_factors" VALUES('ireland','deep bedding','DxD_calves_m',0.042,0.263,NULL,NULL,'inventory','iir2026','Section 5.2.1, p. 115; Annex E Table E.7','Calves housed on straw');
INSERT INTO "manure_storage_nh3_factors" VALUES('ireland','deep bedding','DxD_calves_f',0.042,0.263,NULL,NULL,'inventory','iir2026','Section 5.2.1, p. 115; Annex E Table E.7','Calves housed on straw');
INSERT INTO "manure_storage_nh3_factors" VALUES('ireland','deep bedding','DxB_calves_m',0.042,0.263,NULL,NULL,'inventory','iir2026','Section 5.2.1, p. 115; Annex E Table E.7','Calves housed on straw');
INSERT INTO "manure_storage_nh3_factors" VALUES('ireland','deep bedding','DxB_calves_f',0.042,0.263,NULL,NULL,'inventory','iir2026','Section 5.2.1, p. 115; Annex E Table E.7','Calves housed on straw');
INSERT INTO "manure_storage_nh3_factors" VALUES('ireland','deep bedding','BxB_calves_m',0.042,0.263,NULL,NULL,'inventory','iir2026','Section 5.2.1, p. 115; Annex E Table E.7','Calves housed on straw');
INSERT INTO "manure_storage_nh3_factors" VALUES('ireland','deep bedding','BxB_calves_f',0.042,0.263,NULL,NULL,'inventory','iir2026','Section 5.2.1, p. 115; Annex E Table E.7','Calves housed on straw');
INSERT INTO "manure_storage_nh3_factors" VALUES('ireland','solid','all',0.168,0.263,NULL,NULL,'inventory','iir2026','Section 5.2.1, p. 115; Annex E Table E.7','House on straw; solid manure heap. Farm LCA workbook REFS!F25 (0.168) and F27 (0.35)');
INSERT INTO "manure_storage_nh3_factors" VALUES('ireland','solid','DxD_calves_m',0.042,0.263,NULL,NULL,'inventory','iir2026','Section 5.2.1, p. 115; Annex E Table E.7','Calves housed on straw');
INSERT INTO "manure_storage_nh3_factors" VALUES('ireland','solid','DxD_calves_f',0.042,0.263,NULL,NULL,'inventory','iir2026','Section 5.2.1, p. 115; Annex E Table E.7','Calves housed on straw');
INSERT INTO "manure_storage_nh3_factors" VALUES('ireland','solid','DxB_calves_m',0.042,0.263,NULL,NULL,'inventory','iir2026','Section 5.2.1, p. 115; Annex E Table E.7','Calves housed on straw');
INSERT INTO "manure_storage_nh3_factors" VALUES('ireland','solid','DxB_calves_f',0.042,0.263,NULL,NULL,'inventory','iir2026','Section 5.2.1, p. 115; Annex E Table E.7','Calves housed on straw');
INSERT INTO "manure_storage_nh3_factors" VALUES('ireland','solid','BxB_calves_m',0.042,0.263,NULL,NULL,'inventory','iir2026','Section 5.2.1, p. 115; Annex E Table E.7','Calves housed on straw');
INSERT INTO "manure_storage_nh3_factors" VALUES('ireland','solid','BxB_calves_f',0.042,0.263,NULL,NULL,'inventory','iir2026','Section 5.2.1, p. 115; Annex E Table E.7','Calves housed on straw');
INSERT INTO "manure_storage_nh3_factors" VALUES('ireland','biodigester','all',0.1,0.1,NULL,NULL,'workbook','farm_lca_workbook','no source note in the workbook','REFS!AR30 (store). Not changed: the house value should be that of a slurry house (0.277); to be reviewed with digestion');
INSERT INTO "manure_storage_nh3_factors" VALUES('ireland','cattle_nid_default','dairy_cows',0.271986,0.063137,0.954,0.046,'inventory','iir2026','Derived from section 5.2.1, p. 115, and Annex E Tables E.2.1 and E.7 (2020); bedding shares as in manure_storage_n2o_factors (NID 2026 Annex 3.3)','Not printed in the report. House: slurry share x 0.277 + deep bedding share x 0.168. Store: slurry share x (93% covered x 0.05 + 7% uncovered x 0.10) + deep bedding share x 0.263');
INSERT INTO "manure_storage_nh3_factors" VALUES('ireland','cattle_nid_default','suckler_cows',0.2678876,0.0710142,0.9164,0.0836,'inventory','iir2026','Derived from section 5.2.1, p. 115, and Annex E Tables E.2.1 and E.7 (2020); bedding shares as in manure_storage_n2o_factors (NID 2026 Annex 3.3)','Not printed in the report. House: slurry share x 0.277 + deep bedding share x 0.168. Store: slurry share x (93% covered x 0.05 + 7% uncovered x 0.10) + deep bedding share x 0.263');
INSERT INTO "manure_storage_nh3_factors" VALUES('ireland','cattle_nid_default','bulls',0.25302,0.09959,0.78,0.22,'inventory','iir2026','Derived from section 5.2.1, p. 115, and Annex E Tables E.2.1 and E.7 (2020); bedding shares as in manure_storage_n2o_factors (NID 2026 Annex 3.3)','Not printed in the report. House: slurry share x 0.277 + deep bedding share x 0.168. Store: slurry share x (93% covered x 0.05 + 7% uncovered x 0.10) + deep bedding share x 0.263');
INSERT INTO "manure_storage_nh3_factors" VALUES('ireland','cattle_nid_default','DxD_calves_m',0.17125,0.147775,0.55,0.45,'inventory','iir2026','Derived from section 5.2.1, p. 115, and Annex E Tables E.2.1 and E.7 (2020); bedding shares as in manure_storage_n2o_factors (NID 2026 Annex 3.3)','Not printed in the report. House: slurry share x 0.277 + deep bedding share x 0.042. Store: slurry share x (93% covered x 0.05 + 7% uncovered x 0.10) + deep bedding share x 0.263');
INSERT INTO "manure_storage_nh3_factors" VALUES('ireland','cattle_nid_default','DxD_calves_f',0.17125,0.147775,0.55,0.45,'inventory','iir2026','Derived from section 5.2.1, p. 115, and Annex E Tables E.2.1 and E.7 (2020); bedding shares as in manure_storage_n2o_factors (NID 2026 Annex 3.3)','Not printed in the report. House: slurry share x 0.277 + deep bedding share x 0.042. Store: slurry share x (93% covered x 0.05 + 7% uncovered x 0.10) + deep bedding share x 0.263');
INSERT INTO "manure_storage_nh3_factors" VALUES('ireland','cattle_nid_default','DxB_calves_m',0.17125,0.147775,0.55,0.45,'inventory','iir2026','Derived from section 5.2.1, p. 115, and Annex E Tables E.2.1 and E.7 (2020); bedding shares as in manure_storage_n2o_factors (NID 2026 Annex 3.3)','Not printed in the report. House: slurry share x 0.277 + deep bedding share x 0.042. Store: slurry share x (93% covered x 0.05 + 7% uncovered x 0.10) + deep bedding share x 0.263');
INSERT INTO "manure_storage_nh3_factors" VALUES('ireland','cattle_nid_default','DxB_calves_f',0.17125,0.147775,0.55,0.45,'inventory','iir2026','Derived from section 5.2.1, p. 115, and Annex E Tables E.2.1 and E.7 (2020); bedding shares as in manure_storage_n2o_factors (NID 2026 Annex 3.3)','Not printed in the report. House: slurry share x 0.277 + deep bedding share x 0.042. Store: slurry share x (93% covered x 0.05 + 7% uncovered x 0.10) + deep bedding share x 0.263');
INSERT INTO "manure_storage_nh3_factors" VALUES('ireland','cattle_nid_default','BxB_calves_m',0.17125,0.147775,0.55,0.45,'inventory','iir2026','Derived from section 5.2.1, p. 115, and Annex E Tables E.2.1 and E.7 (2020); bedding shares as in manure_storage_n2o_factors (NID 2026 Annex 3.3)','Not printed in the report. House: slurry share x 0.277 + deep bedding share x 0.042. Store: slurry share x (93% covered x 0.05 + 7% uncovered x 0.10) + deep bedding share x 0.263');
INSERT INTO "manure_storage_nh3_factors" VALUES('ireland','cattle_nid_default','BxB_calves_f',0.17125,0.147775,0.55,0.45,'inventory','iir2026','Derived from section 5.2.1, p. 115, and Annex E Tables E.2.1 and E.7 (2020); bedding shares as in manure_storage_n2o_factors (NID 2026 Annex 3.3)','Not printed in the report. House: slurry share x 0.277 + deep bedding share x 0.042. Store: slurry share x (93% covered x 0.05 + 7% uncovered x 0.10) + deep bedding share x 0.263');
INSERT INTO "manure_storage_nh3_factors" VALUES('ireland','cattle_nid_default','DxD_heifers_less_2_yr',0.2616528,0.0829976,0.8592,0.1408,'inventory','iir2026','Derived from section 5.2.1, p. 115, and Annex E Tables E.2.1 and E.7 (2020); bedding shares as in manure_storage_n2o_factors (NID 2026 Annex 3.3)','Not printed in the report. House: slurry share x 0.277 + deep bedding share x 0.168. Store: slurry share x (93% covered x 0.05 + 7% uncovered x 0.10) + deep bedding share x 0.263');
INSERT INTO "manure_storage_nh3_factors" VALUES('ireland','cattle_nid_default','DxD_heifers_more_2_yr',0.2616528,0.0829976,0.8592,0.1408,'inventory','iir2026','Derived from section 5.2.1, p. 115, and Annex E Tables E.2.1 and E.7 (2020); bedding shares as in manure_storage_n2o_factors (NID 2026 Annex 3.3)','Not printed in the report. House: slurry share x 0.277 + deep bedding share x 0.168. Store: slurry share x (93% covered x 0.05 + 7% uncovered x 0.10) + deep bedding share x 0.263');
INSERT INTO "manure_storage_nh3_factors" VALUES('ireland','cattle_nid_default','DxD_steers_less_2_yr',0.2616528,0.0829976,0.8592,0.1408,'inventory','iir2026','Derived from section 5.2.1, p. 115, and Annex E Tables E.2.1 and E.7 (2020); bedding shares as in manure_storage_n2o_factors (NID 2026 Annex 3.3)','Not printed in the report. House: slurry share x 0.277 + deep bedding share x 0.168. Store: slurry share x (93% covered x 0.05 + 7% uncovered x 0.10) + deep bedding share x 0.263');
INSERT INTO "manure_storage_nh3_factors" VALUES('ireland','cattle_nid_default','DxD_steers_more_2_yr',0.2616528,0.0829976,0.8592,0.1408,'inventory','iir2026','Derived from section 5.2.1, p. 115, and Annex E Tables E.2.1 and E.7 (2020); bedding shares as in manure_storage_n2o_factors (NID 2026 Annex 3.3)','Not printed in the report. House: slurry share x 0.277 + deep bedding share x 0.168. Store: slurry share x (93% covered x 0.05 + 7% uncovered x 0.10) + deep bedding share x 0.263');
INSERT INTO "manure_storage_nh3_factors" VALUES('ireland','cattle_nid_default','DxB_heifers_less_2_yr',0.2616528,0.0829976,0.8592,0.1408,'inventory','iir2026','Derived from section 5.2.1, p. 115, and Annex E Tables E.2.1 and E.7 (2020); bedding shares as in manure_storage_n2o_factors (NID 2026 Annex 3.3)','Not printed in the report. House: slurry share x 0.277 + deep bedding share x 0.168. Store: slurry share x (93% covered x 0.05 + 7% uncovered x 0.10) + deep bedding share x 0.263');
INSERT INTO "manure_storage_nh3_factors" VALUES('ireland','cattle_nid_default','DxB_heifers_more_2_yr',0.2616528,0.0829976,0.8592,0.1408,'inventory','iir2026','Derived from section 5.2.1, p. 115, and Annex E Tables E.2.1 and E.7 (2020); bedding shares as in manure_storage_n2o_factors (NID 2026 Annex 3.3)','Not printed in the report. House: slurry share x 0.277 + deep bedding share x 0.168. Store: slurry share x (93% covered x 0.05 + 7% uncovered x 0.10) + deep bedding share x 0.263');
INSERT INTO "manure_storage_nh3_factors" VALUES('ireland','cattle_nid_default','DxB_steers_less_2_yr',0.2616528,0.0829976,0.8592,0.1408,'inventory','iir2026','Derived from section 5.2.1, p. 115, and Annex E Tables E.2.1 and E.7 (2020); bedding shares as in manure_storage_n2o_factors (NID 2026 Annex 3.3)','Not printed in the report. House: slurry share x 0.277 + deep bedding share x 0.168. Store: slurry share x (93% covered x 0.05 + 7% uncovered x 0.10) + deep bedding share x 0.263');
INSERT INTO "manure_storage_nh3_factors" VALUES('ireland','cattle_nid_default','DxB_steers_more_2_yr',0.2616528,0.0829976,0.8592,0.1408,'inventory','iir2026','Derived from section 5.2.1, p. 115, and Annex E Tables E.2.1 and E.7 (2020); bedding shares as in manure_storage_n2o_factors (NID 2026 Annex 3.3)','Not printed in the report. House: slurry share x 0.277 + deep bedding share x 0.168. Store: slurry share x (93% covered x 0.05 + 7% uncovered x 0.10) + deep bedding share x 0.263');
INSERT INTO "manure_storage_nh3_factors" VALUES('ireland','cattle_nid_default','BxB_heifers_less_2_yr',0.2616528,0.0829976,0.8592,0.1408,'inventory','iir2026','Derived from section 5.2.1, p. 115, and Annex E Tables E.2.1 and E.7 (2020); bedding shares as in manure_storage_n2o_factors (NID 2026 Annex 3.3)','Not printed in the report. House: slurry share x 0.277 + deep bedding share x 0.168. Store: slurry share x (93% covered x 0.05 + 7% uncovered x 0.10) + deep bedding share x 0.263');
INSERT INTO "manure_storage_nh3_factors" VALUES('ireland','cattle_nid_default','BxB_heifers_more_2_yr',0.2616528,0.0829976,0.8592,0.1408,'inventory','iir2026','Derived from section 5.2.1, p. 115, and Annex E Tables E.2.1 and E.7 (2020); bedding shares as in manure_storage_n2o_factors (NID 2026 Annex 3.3)','Not printed in the report. House: slurry share x 0.277 + deep bedding share x 0.168. Store: slurry share x (93% covered x 0.05 + 7% uncovered x 0.10) + deep bedding share x 0.263');
INSERT INTO "manure_storage_nh3_factors" VALUES('ireland','cattle_nid_default','BxB_steers_less_2_yr',0.2616528,0.0829976,0.8592,0.1408,'inventory','iir2026','Derived from section 5.2.1, p. 115, and Annex E Tables E.2.1 and E.7 (2020); bedding shares as in manure_storage_n2o_factors (NID 2026 Annex 3.3)','Not printed in the report. House: slurry share x 0.277 + deep bedding share x 0.168. Store: slurry share x (93% covered x 0.05 + 7% uncovered x 0.10) + deep bedding share x 0.263');
INSERT INTO "manure_storage_nh3_factors" VALUES('ireland','cattle_nid_default','BxB_steers_more_2_yr',0.2616528,0.0829976,0.8592,0.1408,'inventory','iir2026','Derived from section 5.2.1, p. 115, and Annex E Tables E.2.1 and E.7 (2020); bedding shares as in manure_storage_n2o_factors (NID 2026 Annex 3.3)','Not printed in the report. House: slurry share x 0.277 + deep bedding share x 0.168. Store: slurry share x (93% covered x 0.05 + 7% uncovered x 0.10) + deep bedding share x 0.263');
CREATE TABLE "manure_store_names" (
	"old_name"	TEXT,
	"new_name"	TEXT,
	"note"	TEXT
);
INSERT INTO "manure_store_names" VALUES('tank liquid','tank_liquid_covered','Renamed in 0.4.0; the old name is to be removed in the next release');
INSERT INTO "manure_store_names" VALUES('tank solid','tank_liquid_uncovered','Renamed in 0.4.0; the old name is to be removed in the next release. It never meant solid manure');
CREATE TABLE "methane_conversion_factors" (
	"ef_country"	TEXT,
	"animal_group"	TEXT,
	"milk_level"	TEXT,
	"diet"	TEXT,
	"milk_from"	REAL,
	"milk_to"	REAL,
	"feed_digestibility"	TEXT,
	"neutral_detergent_fibre"	TEXT,
	"methane_conversion_factor"	REAL,
	"is_default"	INTEGER,
	"status"	TEXT,
	"source_id"	TEXT,
	"reference"	TEXT,
	"note"	TEXT
);
INSERT INTO "methane_conversion_factors" VALUES('ireland','dairy_cows','low','any',NULL,5000.0,'62 or less','over 38',0.065,1,'ipcc','ipcc2019_v4_ch10','Table 10.12 (Updated), p. 10.46','Under 5,000 kg. NID 2026 p. 168 uses 6.5% below 5,000 kg too');
INSERT INTO "methane_conversion_factors" VALUES('ireland','dairy_cows','medium','any',5000.0,8500.0,'63-70','over 37',0.063,1,'ipcc','ipcc2019_v4_ch10','Table 10.12 (Updated), p. 10.46','Both limits included. NID 2026 p. 168 uses 6.3% over 5,000 kg. Ireland 2012-2024: 5,149 to 5,974 kg per cow (NID 2026 Annex 3.3 Table 3.3.J(ii))');
INSERT INTO "methane_conversion_factors" VALUES('ireland','dairy_cows','high','high_fibre',8500.0,NULL,'70 or more','35 or more',0.06,1,'ipcc','ipcc2019_v4_ch10','Table 10.12 (Updated), p. 10.46; text p. 10.44','Over 8,500 kg. The default over 8,500 kg: the value for high production on high quality silage');
INSERT INTO "methane_conversion_factors" VALUES('ireland','dairy_cows','high','low_fibre',8500.0,NULL,'70 or more','35 or less',0.057,0,'ipcc','ipcc2019_v4_ch10','Table 10.12 (Updated), p. 10.46','Over 8,500 kg, for diets low in fibre. Not used unless asked for; the package holds no fibre content');
INSERT INTO "methane_conversion_factors" VALUES('ireland','other_cattle','any','good_quality_forage',NULL,NULL,'62-71',NULL,0.063,1,'ipcc','ipcc2019_v4_ch10','Table 10.12 (Updated), p. 10.46','Over 75% high quality forage, or mixed rations with 15 to 75% forage. The default for every cohort but dairy cows; NID 2026 p. 168 uses 6.3%');
INSERT INTO "methane_conversion_factors" VALUES('ireland','other_cattle','any','low_quality_forage',NULL,NULL,'62 or less',NULL,0.07,0,'ipcc','ipcc2019_v4_ch10','Table 10.12 (Updated), p. 10.46','Over 75% forage, low quality. Not used unless asked for');
INSERT INTO "methane_conversion_factors" VALUES('ireland','other_cattle','any','feedlot',NULL,NULL,'72 or more',NULL,0.04,0,'ipcc','ipcc2019_v4_ch10','Table 10.12 (Updated), p. 10.46','0 to 15% forage, all grains but steam-flaked corn. Not used unless asked for');
INSERT INTO "methane_conversion_factors" VALUES('ireland','other_cattle','any','feedlot_steam_flaked_corn',NULL,NULL,'75 or more',NULL,0.03,0,'ipcc','ipcc2019_v4_ch10','Table 10.12 (Updated), p. 10.46','0 to 10% forage. Not used unless asked for');
CREATE TABLE "p_excretion_by_cohort" (
	"ef_country"	TEXT,
	"cohort"	TEXT,
	"milk_yield_min"	REAL,
	"milk_yield_max"	REAL,
	"p_excreted"	REAL,
	"status"	TEXT,
	"source_id"	TEXT,
	"reference"	TEXT,
	"note"	TEXT
);
INSERT INTO "p_excretion_by_cohort" VALUES('ireland','dairy_cows',NULL,4500.0,12.0,'literature','si_42_2025','Article 10, Schedule 2 Table 6: Dairy cow band 1 (<4,500 kg milk yield per annum)','Band from the cow''s milk input (daily_milk x milk density x 365)');
INSERT INTO "p_excretion_by_cohort" VALUES('ireland','dairy_cows',4500.0,6500.0,13.6,'literature','si_42_2025','Article 10, Schedule 2 Table 6: Dairy cow band 2 (4,500 - 6,500 kg milk yield per annum)','Applies at exactly 4,500 and 6,500 kg, as in the statute');
INSERT INTO "p_excretion_by_cohort" VALUES('ireland','dairy_cows',6500.0,NULL,15.8,'literature','si_42_2025','Article 10, Schedule 2 Table 6: Dairy cow band 3 (>6,500 kg milk yield per annum)',NULL);
INSERT INTO "p_excretion_by_cohort" VALUES('ireland','suckler_cows',NULL,NULL,10.0,'literature','si_42_2025','Article 10, Schedule 2 Table 6: Suckler cow',NULL);
INSERT INTO "p_excretion_by_cohort" VALUES('ireland','bulls',NULL,NULL,10.0,'literature','si_42_2025','Article 10, Schedule 2 Table 6: Cattle > 2 years (no line for bulls; owner, 2026-12-18)',NULL);
INSERT INTO "p_excretion_by_cohort" VALUES('ireland','DxD_calves_m',NULL,NULL,2.9,'literature','si_42_2025','Article 10, Schedule 2 Table 6: Calf (0 to 90 days of age) 0.1 + cattle (aged 91 days and older for the remainder of the first year of life) 2.8',NULL);
INSERT INTO "p_excretion_by_cohort" VALUES('ireland','DxD_calves_f',NULL,NULL,2.9,'literature','si_42_2025','Article 10, Schedule 2 Table 6: Calf (0 to 90 days of age) 0.1 + cattle (aged 91 days and older for the remainder of the first year of life) 2.8',NULL);
INSERT INTO "p_excretion_by_cohort" VALUES('ireland','DxB_calves_m',NULL,NULL,2.9,'literature','si_42_2025','Article 10, Schedule 2 Table 6: Calf (0 to 90 days of age) 0.1 + cattle (aged 91 days and older for the remainder of the first year of life) 2.8',NULL);
INSERT INTO "p_excretion_by_cohort" VALUES('ireland','DxB_calves_f',NULL,NULL,2.9,'literature','si_42_2025','Article 10, Schedule 2 Table 6: Calf (0 to 90 days of age) 0.1 + cattle (aged 91 days and older for the remainder of the first year of life) 2.8',NULL);
INSERT INTO "p_excretion_by_cohort" VALUES('ireland','BxB_calves_m',NULL,NULL,2.9,'literature','si_42_2025','Article 10, Schedule 2 Table 6: Calf (0 to 90 days of age) 0.1 + cattle (aged 91 days and older for the remainder of the first year of life) 2.8',NULL);
INSERT INTO "p_excretion_by_cohort" VALUES('ireland','BxB_calves_f',NULL,NULL,2.9,'literature','si_42_2025','Article 10, Schedule 2 Table 6: Calf (0 to 90 days of age) 0.1 + cattle (aged 91 days and older for the remainder of the first year of life) 2.8',NULL);
INSERT INTO "p_excretion_by_cohort" VALUES('ireland','DxD_heifers_less_2_yr',NULL,NULL,8.0,'literature','si_42_2025','Article 10, Schedule 2 Table 6: Cattle (female 1-2 years old)',NULL);
INSERT INTO "p_excretion_by_cohort" VALUES('ireland','DxD_steers_less_2_yr',NULL,NULL,9.0,'literature','si_42_2025','Article 10, Schedule 2 Table 6: Cattle (male 1-2 years old)',NULL);
INSERT INTO "p_excretion_by_cohort" VALUES('ireland','DxD_heifers_more_2_yr',NULL,NULL,10.0,'literature','si_42_2025','Article 10, Schedule 2 Table 6: Cattle > 2 years',NULL);
INSERT INTO "p_excretion_by_cohort" VALUES('ireland','DxD_steers_more_2_yr',NULL,NULL,10.0,'literature','si_42_2025','Article 10, Schedule 2 Table 6: Cattle > 2 years',NULL);
INSERT INTO "p_excretion_by_cohort" VALUES('ireland','DxB_heifers_less_2_yr',NULL,NULL,8.0,'literature','si_42_2025','Article 10, Schedule 2 Table 6: Cattle (female 1-2 years old)',NULL);
INSERT INTO "p_excretion_by_cohort" VALUES('ireland','DxB_steers_less_2_yr',NULL,NULL,9.0,'literature','si_42_2025','Article 10, Schedule 2 Table 6: Cattle (male 1-2 years old)',NULL);
INSERT INTO "p_excretion_by_cohort" VALUES('ireland','DxB_heifers_more_2_yr',NULL,NULL,10.0,'literature','si_42_2025','Article 10, Schedule 2 Table 6: Cattle > 2 years',NULL);
INSERT INTO "p_excretion_by_cohort" VALUES('ireland','DxB_steers_more_2_yr',NULL,NULL,10.0,'literature','si_42_2025','Article 10, Schedule 2 Table 6: Cattle > 2 years',NULL);
INSERT INTO "p_excretion_by_cohort" VALUES('ireland','BxB_heifers_less_2_yr',NULL,NULL,8.0,'literature','si_42_2025','Article 10, Schedule 2 Table 6: Cattle (female 1-2 years old)',NULL);
INSERT INTO "p_excretion_by_cohort" VALUES('ireland','BxB_steers_less_2_yr',NULL,NULL,9.0,'literature','si_42_2025','Article 10, Schedule 2 Table 6: Cattle (male 1-2 years old)',NULL);
INSERT INTO "p_excretion_by_cohort" VALUES('ireland','BxB_heifers_more_2_yr',NULL,NULL,10.0,'literature','si_42_2025','Article 10, Schedule 2 Table 6: Cattle > 2 years',NULL);
INSERT INTO "p_excretion_by_cohort" VALUES('ireland','BxB_steers_more_2_yr',NULL,NULL,10.0,'literature','si_42_2025','Article 10, Schedule 2 Table 6: Cattle > 2 years',NULL);
CREATE TABLE "row_sources" (
    "table_name" TEXT, "row_number" INTEGER, "row_key" TEXT, "status" TEXT,
    "source_id" TEXT, "reference" TEXT, "workbook_cell" TEXT, "note" TEXT
);
INSERT INTO "row_sources" VALUES('grass_database',1,'Andropogon','workbook','farm_lca_workbook','primary source not traced','REFS!X-AB, native pasture list','Tropical genus (Latin America option); kept as a type');
INSERT INTO "row_sources" VALUES('grass_database',2,'Avena','workbook','farm_lca_workbook','primary source not traced','REFS!X-AB, native pasture list','Tropical genus (Latin America option); kept as a type');
INSERT INTO "row_sources" VALUES('grass_database',3,'Axonopus','workbook','farm_lca_workbook','primary source not traced','REFS!X-AB, native pasture list','Tropical genus (Latin America option); kept as a type');
INSERT INTO "row_sources" VALUES('grass_database',4,'Brachiaria','workbook','farm_lca_workbook','primary source not traced','REFS!X-AB, native pasture list','Tropical genus (Latin America option); kept as a type');
INSERT INTO "row_sources" VALUES('grass_database',5,'Chloris','workbook','farm_lca_workbook','primary source not traced','REFS!X-AB, native pasture list','Tropical genus (Latin America option); kept as a type');
INSERT INTO "row_sources" VALUES('grass_database',6,'Cratyla','workbook','farm_lca_workbook','primary source not traced','REFS!X-AB, native pasture list','Tropical genus (Latin America option); kept as a type');
INSERT INTO "row_sources" VALUES('grass_database',7,'Cynodon','workbook','farm_lca_workbook','primary source not traced','REFS!X-AB, native pasture list','Tropical genus (Latin America option); kept as a type');
INSERT INTO "row_sources" VALUES('grass_database',8,'Dichanthium','workbook','farm_lca_workbook','primary source not traced','REFS!X-AB, native pasture list','Tropical genus (Latin America option); kept as a type');
INSERT INTO "row_sources" VALUES('grass_database',9,'Festuca','workbook','farm_lca_workbook','primary source not traced','REFS!X-AB, native pasture list','Tropical genus (Latin America option); kept as a type');
INSERT INTO "row_sources" VALUES('grass_database',10,'Glyricidia','workbook','farm_lca_workbook','primary source not traced','REFS!X-AB, native pasture list','Tropical genus (Latin America option); kept as a type');
INSERT INTO "row_sources" VALUES('grass_database',11,'Hermarthria','workbook','farm_lca_workbook','primary source not traced','REFS!X-AB, native pasture list','Tropical genus (Latin America option); kept as a type');
INSERT INTO "row_sources" VALUES('grass_database',12,'Hyparrhenia','workbook','farm_lca_workbook','primary source not traced','REFS!X-AB, native pasture list','Tropical genus (Latin America option); kept as a type');
INSERT INTO "row_sources" VALUES('grass_database',13,'Ischaemum','workbook','farm_lca_workbook','primary source not traced','REFS!X-AB, native pasture list','Tropical genus (Latin America option); kept as a type');
INSERT INTO "row_sources" VALUES('grass_database',14,'Leucaena','workbook','farm_lca_workbook','primary source not traced','REFS!X-AB, native pasture list','Tropical genus (Latin America option); kept as a type');
INSERT INTO "row_sources" VALUES('grass_database',15,'Lolium','workbook','farm_lca_workbook','primary source not traced','REFS!X-AB, native pasture list','Tropical genus (Latin America option); kept as a type');
INSERT INTO "row_sources" VALUES('grass_database',16,'Lotus','workbook','farm_lca_workbook','primary source not traced','REFS!X-AB, native pasture list','Tropical genus (Latin America option); kept as a type');
INSERT INTO "row_sources" VALUES('grass_database',17,'Melinis','workbook','farm_lca_workbook','primary source not traced','REFS!X-AB, native pasture list','Tropical genus (Latin America option); kept as a type');
INSERT INTO "row_sources" VALUES('grass_database',18,'Morus','workbook','farm_lca_workbook','primary source not traced','REFS!X-AB, native pasture list','Tropical genus (Latin America option); kept as a type');
INSERT INTO "row_sources" VALUES('grass_database',19,'Panicum','workbook','farm_lca_workbook','primary source not traced','REFS!X-AB, native pasture list','Tropical genus (Latin America option); kept as a type');
INSERT INTO "row_sources" VALUES('grass_database',20,'Paspalum','workbook','farm_lca_workbook','primary source not traced','REFS!X-AB, native pasture list','Tropical genus (Latin America option); kept as a type');
INSERT INTO "row_sources" VALUES('grass_database',21,'Pennisetum','workbook','farm_lca_workbook','primary source not traced','REFS!X-AB, native pasture list','Tropical genus (Latin America option); kept as a type');
INSERT INTO "row_sources" VALUES('grass_database',22,'Phalaris','workbook','farm_lca_workbook','primary source not traced','REFS!X-AB, native pasture list','Tropical genus (Latin America option); kept as a type');
INSERT INTO "row_sources" VALUES('grass_database',23,'Secale','workbook','farm_lca_workbook','primary source not traced','REFS!X-AB, native pasture list','Tropical genus (Latin America option); kept as a type');
INSERT INTO "row_sources" VALUES('grass_database',24,'Setaria','workbook','farm_lca_workbook','primary source not traced','REFS!X-AB, native pasture list','Tropical genus (Latin America option); kept as a type');
INSERT INTO "row_sources" VALUES('grass_database',25,'Sorghum','workbook','farm_lca_workbook','primary source not traced','REFS!X-AB, native pasture list','Tropical genus (Latin America option); kept as a type');
INSERT INTO "row_sources" VALUES('grass_database',26,'Stylosanthes','workbook','farm_lca_workbook','primary source not traced','REFS!X-AB, native pasture list','Tropical genus (Latin America option); kept as a type');
INSERT INTO "row_sources" VALUES('grass_database',27,'Tiothonia','workbook','farm_lca_workbook','primary source not traced','REFS!X-AB, native pasture list','Tropical genus (Latin America option); kept as a type');
INSERT INTO "row_sources" VALUES('grass_database',28,'Trifolium','workbook','farm_lca_workbook','primary source not traced','REFS!X-AB, native pasture list','Tropical genus (Latin America option); kept as a type');
INSERT INTO "row_sources" VALUES('grass_database',29,'Trifolium_repens','workbook','farm_lca_workbook','primary source not traced','REFS!X-AB, native pasture list','Tropical genus (Latin America option); kept as a type');
INSERT INTO "row_sources" VALUES('grass_database',30,'Urochoa','workbook','farm_lca_workbook','primary source not traced','REFS!X-AB, native pasture list','Tropical genus (Latin America option); kept as a type');
INSERT INTO "row_sources" VALUES('grass_database',31,'Vicia','workbook','farm_lca_workbook','primary source not traced','REFS!X-AB, native pasture list','Tropical genus (Latin America option); kept as a type');
INSERT INTO "row_sources" VALUES('grass_database',32,'irish_grass','workbook','farm_lca_workbook','Fields!C10, E10 (pasture DE 0.7, typed in, all year)','Fields!C10, E10','Digestibility 70% is a calibrated value, not a measured one: one seasonal figure for grazed grass and silage together, used with the IPCC REM and REG as printed (Eq 10.14, 10.15). Check: dairy cow with the NID 2026 Table 3.3.J inputs, gross energy -2.5% to +0.4% of the NID every year 1990-2024, mean -0.9% (2020: 268.0 against 273.1 MJ a day), with activity energy charged outdoors only (dossier C9; +0.6% to +4.2% before). Sourced split not used: O''Mara (2006) Table A2.1 energy digestibility (grass about 78%, silage 67%) by hours outdoors gives -4.8% to -7.2%, and enteric CH4 402.1 against 432.1 kt (2020); the NID''s 80/70 (p. 175) are organic matter digestibilities. Crude protein 18.5% not used since 0.4.0: grazed grass and silage are read from feed_nutrition (Teagasc); it still counts in the forage average. Gross energy 18.8 MJ per kg dry matter: NID 2026 Annex 3.3.E, Eq 10.32, p. 365, one value for the whole diet (O''Mara 2006); 18.5 with no source until dossier F34 (2026-12-27)');
INSERT INTO "row_sources" VALUES('concentrate_database',1,'concentrate','expert_judgement','ahdb_beef_ration','Dry matter 85% as fed: expert judgement (owner, 2026-12-27), the workbook figure (Milking_cows!M4 and Feed!D15, typed in, no source). Teagasc (2023, teagasc_concentrate_protein) assumes 90% and expects 87% to 91%; the NID gives none. Digestibility 80%: NID 2026 p. 175 (concentrates 80%; O''Mara 2006 organic matter digestibility 0.782 cows, 0.79 other cattle). CP 13.8 (REFS!C50); Gross energy 18.8 MJ per kg dry matter: NID 2026 Annex 3.3.E, Eq 10.32, p. 365, one value for the whole diet (O''Mara 2006); 18.45 until dossier F34 (2026-12-27), the IPCC 2006 default, as in the workbook. con_co2_e and con_po4_e: ecoinvent 3.6, per kg as fed (source ecoinvent36)','Milking_cows!M4, REFS!C49, C50, L20, M20','Since 0.4.0 (dossier G2, owner 2026-12-19): dry matter 90 -> 85 (90 is the figure Teagasc (2023) assumes) and digestibility 85 (REFS!C49, AHDB Beef Ration Calc) -> 80 (NID). CP 13.8 is not read for cattle when con_type is ''concentrate'': protein by cohort from concentrate_by_cohort (dairy 18.9, beef 17.8). Kept so the table''s average does not move. con_co2_e 0.577 until 0.4.0, with no source (dossier F3). Source of 0.85 asked of the workbook''s author (2026-12-19)');
INSERT INTO "row_sources" VALUES('concentrate_database',2,'Soybean','not_traced','none','','none','Feed type from the Latin America version; kept as a type');
INSERT INTO "row_sources" VALUES('concentrate_database',3,'Maize','not_traced','none','','none','Feed type from the Latin America version; kept as a type');
INSERT INTO "row_sources" VALUES('concentrate_database',4,'Polinaza','not_traced','none','','none','Feed type from the Latin America version; kept as a type');
INSERT INTO "row_sources" VALUES('concentrate_database',5,'Yuca','not_traced','none','','none','Feed type from the Latin America version; kept as a type');
INSERT INTO "row_sources" VALUES('concentrate_database',6,'Molasses','not_traced','none','','none','Feed type from the Latin America version; kept as a type');
INSERT INTO "row_sources" VALUES('concentrate_database',7,'Hay','not_traced','none','','none','Feed type from the Latin America version; kept as a type');
INSERT INTO "row_sources" VALUES('concentrate_database',8,'Citrocom','not_traced','none','','none','Feed type from the Latin America version; kept as a type');
INSERT INTO "row_sources" VALUES('concentrate_database',9,'Pineapple','not_traced','none','','none','Feed type from the Latin America version; kept as a type');
INSERT INTO "row_sources" VALUES('concentrate_database',10,'Silage','not_traced','none','','none','Feed type from the Latin America version; kept as a type');
INSERT INTO "row_sources" VALUES('concentrate_database',11,'Semolina','not_traced','none','','none','Feed type from the Latin America version; kept as a type');
INSERT INTO "row_sources" VALUES('concentrate_database',12,'Banana','not_traced','none','','none','Feed type from the Latin America version; kept as a type');
INSERT INTO "row_sources" VALUES('upstream_database',1,'ammonium_nitrate_fertiliser','literature','ecoinvent','edition not given','REFS!J3:P57','Values match the workbook row');
INSERT INTO "row_sources" VALUES('upstream_database',2,'urea_fert','literature','ecoinvent','edition not given','REFS!J3:P57','Values match the workbook row');
INSERT INTO "row_sources" VALUES('upstream_database',3,'triple_superphosphate','literature','ecoinvent','edition not given','REFS!J3:P57','Values match the workbook row; per kg P2O5: the package converts total_p_fert (kg elemental P) with units.P_TO_P2O5 (dossier Q7b).');
INSERT INTO "row_sources" VALUES('upstream_database',4,'potassium_chloride','literature','ecoinvent','edition not given','REFS!J3:P57','Values match the workbook row; per kg K2O: the package converts total_k_fert (kg elemental K) with units.K_TO_K2O (dossier Q7b).');
INSERT INTO "row_sources" VALUES('upstream_database',5,'lime','literature','ecoinvent','edition not given','REFS!J3:P57','Values match the workbook row');
INSERT INTO "row_sources" VALUES('upstream_database',6,'agrochemicals','literature','ecoinvent','edition not given','REFS!J3:P57','Values match the workbook row');
INSERT INTO "row_sources" VALUES('upstream_database',7,'ww_seed','literature','ecoinvent','edition not given','REFS!J3:P57','Values match the workbook row');
INSERT INTO "row_sources" VALUES('upstream_database',8,'sb_seed','literature','ecoinvent','edition not given','REFS!J3:P57','Values match the workbook row');
INSERT INTO "row_sources" VALUES('upstream_database',9,'osr_seed','literature','ecoinvent','edition not given','REFS!J3:P57','Values match the workbook row');
INSERT INTO "row_sources" VALUES('upstream_database',10,'maize_seed','literature','ecoinvent','edition not given','REFS!J3:P57','Values match the workbook row');
INSERT INTO "row_sources" VALUES('upstream_database',11,'grass_seed','literature','ecoinvent','edition not given','REFS!J3:P57','Values match the workbook row');
INSERT INTO "row_sources" VALUES('upstream_database',12,'diesel_indirect','literature','ecoinvent','edition not given','REFS!J3:P57','Values match the workbook row');
INSERT INTO "row_sources" VALUES('upstream_database',13,'electricity_consumed','literature','ecoinvent39','RER market average','REFS!J16:P16','Values match the workbook row, which names ecoinvent 3.9, RER market average; not checked against ecoinvent itself. Until 0.4.0: 0.01028 kg CO2e and 0.0000396 kg PO4e per kWh, described in the code as Norway hydropower (dossier C5)');
INSERT INTO "row_sources" VALUES('upstream_database',14,'transport_tractor_trailer','literature','ecoinvent','edition not given','REFS!J3:P57','Values match the workbook row');
INSERT INTO "row_sources" VALUES('upstream_database',15,'marginal_electricity','literature','ecoinvent','edition not given','REFS!J3:P57','Values match the workbook row');
INSERT INTO "row_sources" VALUES('upstream_database',16,'concentrate_feed','literature','ecoinvent36','production of concentrate feed, per kg as fed','REFS!J20:P20','kg CO2e 0.577 until 0.4.0, with no source (dossier F3). Not read by the calculation, which uses the concentrate row of concentrate_database');
INSERT INTO "row_sources" VALUES('upstream_database',17,'concentrate_feed_iluc','expert_judgement','farm_lca_workbook','primary source not traced','REFS!J3:P57','Values match the workbook row. Does not look like an ecoinvent entry: recorded as expert judgement (owner, 2026-12-27), to be confirmed by the author of the workbook. Not read by the calculation');
INSERT INTO "row_sources" VALUES('upstream_database',18,'sbmedirect','literature','ecoinvent','edition not given','REFS!J3:P57','Values match the workbook row');
INSERT INTO "row_sources" VALUES('upstream_database',19,'sbme_iluc','expert_judgement','farm_lca_workbook','primary source not traced','REFS!J3:P57','Values match the workbook row. Does not look like an ecoinvent entry: recorded as expert judgement (owner, 2026-12-27), to be confirmed by the author of the workbook. Not read by the calculation');
INSERT INTO "row_sources" VALUES('upstream_database',20,'transport_more_than_16t_ch_av','literature','ecoinvent','edition not given','REFS!J3:P57','Values match the workbook row');
INSERT INTO "row_sources" VALUES('upstream_database',21,'transport_16_to_32 t_euro_iv','literature','ecoinvent','edition not given','REFS!J3:P57','Values match the workbook row');
INSERT INTO "row_sources" VALUES('upstream_database',22,'transport_more_than32t_truck_euro_5','literature','ecoinvent','edition not given','REFS!J3:P57','Values match the workbook row');
INSERT INTO "row_sources" VALUES('upstream_database',23,'liquid_tanker_transport_28t','literature','ecoinvent','edition not given','REFS!J3:P57','Values match the workbook row');
INSERT INTO "row_sources" VALUES('upstream_database',24,'ocean_transport','literature','ecoinvent','edition not given','REFS!J3:P57','Values match the workbook row');
INSERT INTO "row_sources" VALUES('upstream_database',25,'mw_collection_ch','literature','ecoinvent','edition not given','REFS!J3:P57','Values match the workbook row');
INSERT INTO "row_sources" VALUES('upstream_database',26,'landfill_waste','expert_judgement','farm_lca_workbook','primary source not traced','REFS!J3:P57','Values match the workbook row. Does not look like an ecoinvent entry: recorded as expert judgement (owner, 2026-12-27), to be confirmed by the author of the workbook. Not read by the calculation');
INSERT INTO "row_sources" VALUES('upstream_database',27,'oil_heat_100kw_condensing','literature','ecoinvent','edition not given','REFS!J3:P57','Values match the workbook row');
INSERT INTO "row_sources" VALUES('upstream_database',28,'oil_heat_10_kw_condensing','literature','ecoinvent','edition not given','REFS!J3:P57','Values match the workbook row');
INSERT INTO "row_sources" VALUES('upstream_database',29,'natural_gas_heat_less_than_100kw_condensing_modulating','literature','ecoinvent','edition not given','REFS!J42:P42','The workbook''s "< 100 kW". Until 0.4.0 under the name of the row below, so it could not be read (dossier F5)');
INSERT INTO "row_sources" VALUES('upstream_database',30,'natural_gas_heat_more_than_100kw_condensing_modulating','literature','ecoinvent','edition not given','REFS!J43:P43','The workbook''s "> 100 kW". Spelt natual until 0.4.0 (dossier F5)');
INSERT INTO "row_sources" VALUES('upstream_database',31,'coal_electricity','literature','ecoinvent','edition not given','REFS!J3:P57','Values match the workbook row');
INSERT INTO "row_sources" VALUES('upstream_database',32,'miscanthus_combustion_direct','literature','ecoinvent','edition not given','REFS!J3:P57','Values match the workbook row');
INSERT INTO "row_sources" VALUES('upstream_database',33,'biodiesel_trans_and_process','expert_judgement','farm_lca_workbook','primary source not traced','REFS!J3:P57','Values match the workbook row. Does not look like an ecoinvent entry: recorded as expert judgement (owner, 2026-12-27), to be confirmed by the author of the workbook. Not read by the calculation');
INSERT INTO "row_sources" VALUES('upstream_database',34,'ww_bioethanol_trans_and_process','expert_judgement','farm_lca_workbook','primary source not traced','REFS!J3:P57','Values match the workbook row. Does not look like an ecoinvent entry: recorded as expert judgement (owner, 2026-12-27), to be confirmed by the author of the workbook. Not read by the calculation');
INSERT INTO "row_sources" VALUES('upstream_database',35,'sb_bioethanol_trans_and_process','expert_judgement','farm_lca_workbook','primary source not traced','REFS!J3:P57','Values match the workbook row. Does not look like an ecoinvent entry: recorded as expert judgement (owner, 2026-12-27), to be confirmed by the author of the workbook. Not read by the calculation');
INSERT INTO "row_sources" VALUES('upstream_database',36,'diesel_direct','literature','ecoinvent','edition not given','REFS!J3:P57','Values match the workbook row');
INSERT INTO "row_sources" VALUES('upstream_database',37,'petrol_indirect_and_direct','literature','ecoinvent','edition not given','REFS!J3:P57','Values match the workbook row');
INSERT INTO "row_sources" VALUES('upstream_database',38,'palm_oil_direct','literature','ecoinvent','edition not given','REFS!J3:P57','Values match the workbook row');
INSERT INTO "row_sources" VALUES('upstream_database',39,'palm_oil_iluc','expert_judgement','farm_lca_workbook','primary source not traced','REFS!J3:P57','Values match the workbook row. Does not look like an ecoinvent entry: recorded as expert judgement (owner, 2026-12-27), to be confirmed by the author of the workbook. Not read by the calculation');
INSERT INTO "row_sources" VALUES('upstream_database',40,'maize','literature','ecoinvent','edition not given','REFS!J3:P57','Values match the workbook row');
INSERT INTO "row_sources" VALUES('upstream_database',41,'maize_iluc_factor','expert_judgement','farm_lca_workbook','primary source not traced','REFS!J3:P57','Values match the workbook row. Does not look like an ecoinvent entry: recorded as expert judgement (owner, 2026-12-27), to be confirmed by the author of the workbook. Not read by the calculation');
INSERT INTO "row_sources" VALUES('upstream_database',42,'pig_slurry_per_kg_n_excreted','expert_judgement','farm_lca_workbook','primary source not traced','REFS!J3:P57','Values match the workbook row. Does not look like an ecoinvent entry: recorded as expert judgement (owner, 2026-12-27), to be confirmed by the author of the workbook. Not read by the calculation');
CREATE TABLE "sources" (
    "source_id" TEXT, "citation" TEXT, "edition" TEXT, "url" TEXT, "url_checked" TEXT, "note" TEXT
);
INSERT INTO "sources" VALUES('ipcc2006_v4_ch10','IPCC (2006) 2006 IPCC Guidelines for National Greenhouse Gas Inventories, Vol. 4, Ch. 10: Emissions from livestock and manure management','2006','https://www.ipcc-nggip.iges.or.jp/public/2006gl/vol4.html','no','Copy in .goblin-context/data/IPCC/2006/ (not in this repo). Equations 10.3, 10.6, 10.8, 10.14, 10.15, 10.21, 10.23 and 10.24 checked against it, 2026-12-15; Tables 10.4 and 10.7, 2026-12-27');
INSERT INTO "sources" VALUES('ipcc2006_v4_ch11','IPCC (2006) 2006 IPCC Guidelines, Vol. 4, Ch. 11: N2O emissions from managed soils, and CO2 emissions from lime and urea application','2006','https://www.ipcc-nggip.iges.or.jp/public/2006gl/vol4.html','no','Copy in .goblin-context/data/IPCC/2006/ (not in this repo). Equations 11.12 and 11.13 checked against it, 2026-12-27');
INSERT INTO "sources" VALUES('ipcc2019_v4_ch10','IPCC (2019) 2019 Refinement to the 2006 IPCC Guidelines, Vol. 4, Ch. 10: Emissions from livestock and manure management','2019','https://www.ipcc-nggip.iges.or.jp/public/2019rf/vol4.html','no','Copy in .goblin-context/data/IPCC/2019/ (not in this repo). The edition the constants are checked against, 2026-12-15');
INSERT INTO "sources" VALUES('ipcc2019_v4_ch11','IPCC (2019) 2019 Refinement to the 2006 IPCC Guidelines, Vol. 4, Ch. 11','2019','https://www.ipcc-nggip.iges.or.jp/public/2019rf/vol4.html','no','Copy in .goblin-context/data/IPCC/2019/ (not in this repo); Tables 11.1 and 11.3 checked against it, 2026-12-13');
INSERT INTO "sources" VALUES('crt2026','Ireland, Common Reporting Tables (CRT) 2026 submission, V1.0','IRL-CRT-2026-V1.0, 2020 workbook','','no','Copy in .goblin-context/data/inventory/national-inventory-2026/ (not in this repo)');
INSERT INTO "sources" VALUES('nid2026','EPA (2026) Ireland''s National Inventory Document 2026','2026','','no','Copy in .goblin-context/data/inventory/national-inventory-2026/ (not in this repo); cited as printed page');
INSERT INTO "sources" VALUES('nir2024_annex33','EPA (2024) Ireland''s National Inventory Report 2024, Annex 3.3 (workbook "Annex 3.3 Ireland NIR 2024.xlsx")','2024','','no','Copy in .goblin-context/data/inventory/NIR/NIR_2024/ (not in this repo)');
INSERT INTO "sources" VALUES('nir2019','EPA (2019) Ireland''s National Inventory Report 2019','2019','','no','Cited only through the Farm LCA workbook note "2019 NIR"; table and page not yet traced');
INSERT INTO "sources" VALUES('nir2021','EPA (2021) Ireland''s National Inventory Report 2021','2021','','no','Cited only through the Farm LCA workbook note "2021 NIR"; table and page not yet traced');
INSERT INTO "sources" VALUES('uk_nh3_inventory','UK ammonia emissions inventory ("UK NIR NH3" in the Farm LCA workbook)','edition not yet traced','','no','Cited only through the Farm LCA workbook; edition, table and page not yet traced. Its urea 0.45 (REFS!B40, used until 0.4.0) is the urea EFmax of Table A11 in Misselbrook et al., Inventory of Ammonia Emissions from UK Agriculture 2015 (Rothamsted for Defra, October 2016), the ceiling before rate, rain and temperature modifiers (Misselbrook, Sutton and Scholefield 2004, Soil Use and Management 20, 365-372); the UK FracGASF is 0.026-0.043 (UK NID 2026, p. 387)');
INSERT INTO "sources" VALUES('forrestal2016','Forrestal, P.J. et al. (2016) Ammonia emissions from urea, stabilised urea and calcium ammonium nitrate: insights into loss abatement in temperate grassland. Soil Use and Management 32 (S1), 92-100','2016','https://t-stor.teagasc.ie/bitstream/handle/11019/1036/','no','Workbook REFS!E41: urea + NBPT FracGASF = 0.45 x 0.215');
INSERT INTO "sources" VALUES('ahdb_beef_ration','AHDB Beef Ration Calculator, 12% protein compound ("12% protein comp, AHDB Beef Ration Calc" in the Farm LCA workbook)','version not yet traced','','no','Cited only through the Farm LCA workbook');
INSERT INTO "sources" VALUES('ecoinvent','ecoinvent (footprints of fertiliser, lime, fuel, transport and other inputs), impact factors CML','not given','','no','As stated by the author of the Farm LCA workbook (2026-12-22: all its upstream values are ecoinvent and CML); accepted by the owner, 2026-12-27, except nine rows that do not look like ecoinvent entries (status expert_judgement in row_sources); not checked against ecoinvent itself');
INSERT INTO "sources" VALUES('ecoinvent36','ecoinvent v3.6 (production of concentrate feed), impact factors CML 2001','3.6','','no','Edition and method as given by the author of the Farm LCA workbook (2026-12-21); not checked against ecoinvent itself');
INSERT INTO "sources" VALUES('ecoinvent39','ecoinvent v3.9 (electricity, RER market average, per the Farm LCA workbook REFS!J16)','3.9','','no','The electricity row names it; not checked against ecoinvent itself. The other upstream rows: see row_sources');
INSERT INTO "sources" VALUES('farm_lca_workbook','Farm LCA workbook, Farm_LCA_2024.01.17_EXAMPLE_UNMASKED.xlsx, sheet REFS (the ancestor of cattle_lca)','2024-01-17','','no','An origin, not a source: values marked status ''workbook'' still need their primary source traced (RULES.md, 2026-12-10). Not in this repo');
INSERT INTO "sources" VALUES('cml','CML-IA characterisation factors, Institute of Environmental Sciences (CML), Leiden University','version not known','','no','Values taken over from the Farm LCA workbook (TOTAL!P4, Q4); confirmed as CML by the workbook author, 2026-12-14. Document not held');
INSERT INTO "sources" VALUES('jrc_ef31','European Commission, Joint Research Centre: Environmental Footprint reference package 3.1 (EF 3.1), characterisation factors (ILCD format)','3.1','https://knowledge-for-policy.ec.europa.eu/european-platform-life-cycle-assessment-eplca/life-cycle-data-network-lcdn/reference-package_en','no','Copy in .goblin-context/data/JRC/ (not in this repo); extracted by tools/extract_ef31.py. Suggested by the Farm LCA workbook author, 2026-12-14');
INSERT INTO "sources" VALUES('omara2006','O''Mara, F. (2006) Climate Change: Development of Emission Factors for the Irish Cattle Herd. Special Report, ERTDI Report 46 (2000-LS-5.1.1-M1). EPA, Ireland','2006','https://www.epa.ie/publications/research/reports/climate-change-development-of-emission-factors-for-the-irish-cattle-herd.php','2026-12-15','Copy in .goblin-context/data/papers/ (not in this repo); cited as PDF page. The method the NID 2026 cites for organic matter (volatile solids) excretion');
INSERT INTO "sources" VALUES('henn2023','Henn, D., Humphreys, J., Duffy, C., Gibbons, J., Styles, D. (2023) Improved representation of cattle herd dynamics for bio-physical modelling of pathways to a climate neutral land sector. Agricultural Systems 212, 103772','2023','https://doi.org/10.1016/j.agsy.2023.103772','no','The COHORTS herd model, behind the livestock_generation herd numbers, weights and gains. Yearly gains 2006-2020 supplied by the author, 2026-12-15. Copy of the paper in .goblin-context/data/papers/ (not in this repo)');
INSERT INTO "sources" VALUES('iir2026','Rahman, N. et al. (2026) Ireland Informative Inventory Report 2026. Air pollutant emissions in Ireland 1990-2024. EPA, Johnstown Castle, Wexford; with its Annex E (workbook Annex-E-IE-IIR-2026.xlsx)','2026','https://www.epa.ie/publications/monitoring--assessment/climate-change/air-emissions/IIR-2026-Ireland_final.pdf','yes','The ammonia inventory NID 2026 cites (p. 185). Its manure factors are those of the UK NARSES model (Misselbrook and Gilhespy, 2023). Copy in .goblin-context/data/inventory/national-inventory-2026/ (not in this repo); cited as printed page');
INSERT INTO "sources" VALUES('none','No source or origin found yet','','','','status not_traced');
INSERT INTO "sources" VALUES('teagasc_feeds','Teagasc (2026) Nutritional Characteristics of Feed Ingredients for Ruminants. 2 pages','2026 (PDF dated 2026-09-14)','https://teagasc.ie/wp-content/uploads/Nutritional-Characteristics-of-Feed-Ingredients-for-Ruminants.pdf','2026-12-17','A short guide for Irish ruminant diets; it gives no references of its own. All values on a dry matter basis. SHA-256 of the PDF read: e773b11577e4853e14e815fec914e550361e97c858755cb659576455a7ff8cbd');
INSERT INTO "sources" VALUES('teagasc_concentrate_protein','Teagasc (2023) DAFM request for information to inform policy development and responses to stakeholder queries, October 2023: the impact of reducing the maximum crude protein content of concentrates fed to dairy cows','2023 (PDF dated 2024-10-21)','https://teagasc.ie/wp-content/uploads/uploads/media/website/publications/2023/The-impact-of-reducing-the-maximum-crude-protein-content-of-concentrates-fed-to-dairy-cows-.pdf','2026-12-17','Gives the basis of the DAFM industry survey NID 2026 cites for concentrate protein (p. 165): dairy compound feed 16.6% (2015), 16.5% (2017), 16.3% (2019) on a fresh weight basis, pp. 1-2, the same figures as the inventory; converted there at 90% dry matter');
INSERT INTO "sources" VALUES('igfa_ration_protein','Irish Grain and Feed Association (IGFA): Sustainability, average crude protein of dairy and beef rations','web page, figures for 2023 and 2024','https://igfa.ie/sustainability/','2026-12-17','Dairy rations 16.1%, beef rations 15.1% crude protein, as fed (the industry''s figures). Used for beef concentrate');
INSERT INTO "sources" VALUES('si_42_2025','S.I. No. 42 of 2025, European Union (Good Agricultural Practice for Protection of Waters) (Amendment) Regulations 2025','made 2025','https://www.irishstatutebook.ie/eli/2025/si/42/made/en/pdf','2026-12-18','Article 10 substitutes Schedule 2 Table 6 (Annual nutrient excretion rates for livestock) of S.I. 113/2022, the Nitrates Regulations. Used for kg P per head per year');
INSERT INTO "sources" VALUES('si_605_2017','S.I. No. 605 of 2017, European Union (Good Agricultural Practice for Protection of Waters) Regulations 2017','made 2017','https://www.irishstatutebook.ie/eli/2017/si/605/made/en/pdf','2026-12-18','Schedule 2 Table 7: cattle slurry 5.0 kg N and 0.8 kg P per m3. 0.8 kg P = 1.83 kg P2O5, so the workbook''s 1.8 per 5 kg N is P2O5 per N');
INSERT INTO "sources" VALUES('brook2022','Brook et al. (2022) Silvopastoral systems for offsetting livestock emissions in the tropics: a case study of a dairy farm in Costa Rica. Agronomy for Sustainable Development 42, 101','2022','https://doi.org/10.1007/s13593-022-00834-z','2026-12-23','Open access (CC BY). Energy of milk and live weight for milk / meat allocation');
INSERT INTO "sources" VALUES('gcbb12189','Cattle feed or bioenergy? Consequential life cycle assessment of biogas feedstock options on dairy farms. GCB Bioenergy 7, 1034-1049','2015','https://doi.org/10.1111/gcbb.12189','2026-12-23','Copy in .goblin-context/data/papers/ (not in this repo). Used for the share of P that leaches');
INSERT INTO "sources" VALUES('cso_fertiliser_sales','Central Statistics Office (CSO), Fertiliser Sales; data collected and compiled by the Department of Agriculture, Food and the Marine','2021 release (gives 2020)','https://www.cso.ie/en/releasesandpublications/ep/p-fsa/fertilisersales2021/','2026-12-27','National fertiliser sales in tonnes of nutrient, as elemental phosphorus (P) and potassium (K): 44,259 t P and 118,016 t K in 2020. Cited for the unit of total_p_fert and total_k_fert (dossier Q7b)');
INSERT INTO "sources" VALUES('teagasc_fertiliser_survey','Dillon, E., Buckley, C., Moran, B., Lennon, J., Wall, D. (2018) Teagasc National Farm Survey: Fertiliser Use Survey 2005-2015','2018','https://teagasc.ie/wp-content/uploads/media/website/publications/2018/Fertiliser-Use-Survey---290518.pdf','2026-12-27','States N, P and K in elemental form; appendix: P to P2O5 x 2.291, K to K2O x 1.205. Agrees with units.P_TO_P2O5 and units.K_TO_K2O (dossier Q7b)');
CREATE TABLE "upstream_database" (
	"upstream_type"	TEXT,
	"upstream_fu"	TEXT,
	"upstream_kg_co2e"	REAL,
	"upstream_kg_po4e"	REAL,
	"upstream_kg_so2e"	REAL,
	"upstream_mje"	REAL,
	"upstream_kg_sbe"	REAL
);
INSERT INTO "upstream_database" VALUES('ammonium_nitrate_fertiliser','kg n',6.1,0.00678,0.0241,55.71725572,0.0268);
INSERT INTO "upstream_database" VALUES('urea_fert','kg n',3.43,0.00387,0.025,57.5,1.81e-05);
INSERT INTO "upstream_database" VALUES('triple_superphosphate','kg p2o5',2.02,0.0453,0.037,28.27442827,0.0136);
INSERT INTO "upstream_database" VALUES('potassium_chloride','kg k2o',0.495,0.000766,0.00172,8.316008316,0.004);
INSERT INTO "upstream_database" VALUES('lime','kg caco3',0.204,0.0004,0.000683,3.305613306,0.00159);
INSERT INTO "upstream_database" VALUES('agrochemicals','kg a_i',10.1,0.0325,0.0971,174.4282744,0.0839);
INSERT INTO "upstream_database" VALUES('ww_seed','kg',0.574,0.00634,0.00388,3.40956341,0.00164);
INSERT INTO "upstream_database" VALUES('sb_seed','kg',0.407,0.00696,0.00349,2.827442827,0.00136);
INSERT INTO "upstream_database" VALUES('osr_seed','kg',1.73,0.0127,0.018,11.26819127,0.00542);
INSERT INTO "upstream_database" VALUES('maize_seed','kg',1.92,0.0179,0.00796,13.16008316,0.00633);
INSERT INTO "upstream_database" VALUES('grass_seed','kg',1.9,0.00507,0.0102,16.00831601,0.0077);
INSERT INTO "upstream_database" VALUES('diesel_indirect','kg',0.6937,0.00089,0.00619,51.559,0.0248);
INSERT INTO "upstream_database" VALUES('electricity_consumed','kwh_consumed',0.354798906006672,0.00115403566754041,0.00172324332918021,8.53097128317895,4.29671963713349e-06);
INSERT INTO "upstream_database" VALUES('transport_tractor_trailer','kg_or_tkm',0.161,0.000248,0.0011,2.141372141,0.00103);
INSERT INTO "upstream_database" VALUES('marginal_electricity','kwh_generated',0.41976,6.402e-05,0.0002255,7.318087318,0.00352);
INSERT INTO "upstream_database" VALUES('concentrate_feed','kg',0.56,0.00708,0.0041,3.035343035,0.00146);
INSERT INTO "upstream_database" VALUES('concentrate_feed_iluc','kg',0.71,0.000566,0.0,0.0,0.0);
INSERT INTO "upstream_database" VALUES('sbmedirect','kg',0.249336641,0.003934465,0.001770274,6.824616269,0.003282656);
INSERT INTO "upstream_database" VALUES('sbme_iluc','kg',11.02618662,0.003536943,0.0,0.0,0.0);
INSERT INTO "upstream_database" VALUES('transport_more_than_16t_ch_av','tkm',0.106,0.00139,0.00596,1.384615385,0.000666);
INSERT INTO "upstream_database" VALUES('transport_16_to_32 t_euro_iv','tkm',0.134,0.000107,0.00049,1.752598753,0.000843);
INSERT INTO "upstream_database" VALUES('transport_more_than32t_truck_euro_5','tkm',0.0813,6.69e-05,0.000304,1.064449064,0.000512);
INSERT INTO "upstream_database" VALUES('liquid_tanker_transport_28t','tkm',0.0962,0.0009,0.00165,0.708939709,0.000341);
INSERT INTO "upstream_database" VALUES('ocean_transport','tkm',0.00244,7.61e-06,8.05e-05,0.030977131,1.49e-05);
INSERT INTO "upstream_database" VALUES('mw_collection_ch','tkm',1.26,0.0012,0.00552,16.46569647,0.00792);
INSERT INTO "upstream_database" VALUES('landfill_waste','kg',0.517172562,0.000144623,0.000419128,-1.563107642,-0.000751855);
INSERT INTO "upstream_database" VALUES('oil_heat_100kw_condensing','kwhth',0.33732,9.612e-05,0.0007308,4.505613306,0.0021672);
INSERT INTO "upstream_database" VALUES('oil_heat_10_kw_condensing','kwhth',0.3402,0.00010764,0.0007488,4.550519751,0.0021888);
INSERT INTO "upstream_database" VALUES('natural_gas_heat_less_than_100kw_condensing_modulating','kwhth',0.25668,0.00045,0.0022212,4.408316008,0.0021204);
INSERT INTO "upstream_database" VALUES('natural_gas_heat_more_than_100kw_condensing_modulating','kwhth',0.23976,2.88e-05,0.00017712,4.221205821,0.0020304);
INSERT INTO "upstream_database" VALUES('coal_electricity','mj fuel',0.108,0.000105,0.00016,1.783783784,0.000858);
INSERT INTO "upstream_database" VALUES('miscanthus_combustion_direct','kwhth',NULL,5.6e-05,0.0003024,0.0,0.0);
INSERT INTO "upstream_database" VALUES('biodiesel_trans_and_process','t seeds',192.7341117,0.179159731,0.459807925,3198.926049,1.53868343);
INSERT INTO "upstream_database" VALUES('ww_bioethanol_trans_and_process','t ww grain',242.3483185,0.195088925,0.537325631,4055.041042,1.950474741);
INSERT INTO "upstream_database" VALUES('sb_bioethanol_trans_and_process','t sb grain',0.0,0.0,0.0,0.0,0.0);
INSERT INTO "upstream_database" VALUES('diesel_direct','kg',3.0468,0.0,0.0,0.0,0.0);
INSERT INTO "upstream_database" VALUES('petrol_indirect_and_direct','kg',3.886,0.000958,0.00695,52.80665281,0.0254);
INSERT INTO "upstream_database" VALUES('palm_oil_direct','kg',2.33,0.0057,0.0084,0.005966736,2.87e-06);
INSERT INTO "upstream_database" VALUES('palm_oil_iluc','kg',5.330349632,0.002100208,NULL,NULL,NULL);
INSERT INTO "upstream_database" VALUES('maize','kg dm',0.168353489,0.001481882,0.003792413,0.319186411,0.000153529);
INSERT INTO "upstream_database" VALUES('maize_iluc_factor','kg dm',1.860524153,0.000733064,NULL,0.0,0.0);
INSERT INTO "upstream_database" VALUES('pig_slurry_per_kg_n_excreted','kg nex',9.601107714,0.0273275,0.124925714,0.0,0.0);
CREATE TABLE "volatile_solids_feeds" (
	"ef_country"	TEXT,
	"feed"	TEXT,
	"animal_group"	TEXT,
	"gross_energy"	REAL,
	"organic_matter"	REAL,
	"organic_matter_digestibility"	REAL,
	"status"	TEXT,
	"source_id"	TEXT,
	"reference"	TEXT,
	"note"	TEXT
);
INSERT INTO "volatile_solids_feeds" VALUES('ireland','silage','dairy_cows',18.8,0.906,0.7,'literature','omara2006','PDF p. 12; Table A2.1, p. 56 (2003)',NULL);
INSERT INTO "volatile_solids_feeds" VALUES('ireland','silage','suckler_cows',18.4,0.91,0.63,'literature','omara2006','Table A2.3, PDF p. 57 (2003, spring calvers)','Autumn calvers 0.66');
INSERT INTO "volatile_solids_feeds" VALUES('ireland','silage','other_cattle',18.4,0.91,0.66,'literature','omara2006','Table A2.4, PDF p. 58 (2003, growing cattle)','Finishing cattle 18.8 MJ and 0.69');
INSERT INTO "volatile_solids_feeds" VALUES('ireland','concentrate','dairy_cows',18.8,0.942,0.782,'literature','omara2006','PDF p. 12; Table A2.1, p. 56','One mix of the raw materials used in Ireland; used for every con_type');
INSERT INTO "volatile_solids_feeds" VALUES('ireland','concentrate','suckler_cows',18.8,0.942,0.782,'literature','omara2006','Table A2.3, PDF p. 57 (0.94 and 0.78; three decimals on p. 12)','Same mix as dairy cows');
INSERT INTO "volatile_solids_feeds" VALUES('ireland','concentrate','other_cattle',18.4,0.93,0.79,'literature','omara2006','Table A2.4, PDF p. 58','Used for every con_type');
INSERT INTO "volatile_solids_feeds" VALUES('ireland','grass','dairy_cows',18.8,0.92,0.774,'literature','omara2006','PDF p. 12; Table A2.1, p. 56','0.80 to May, 0.78 June-August, 0.74 September on, weighted by the grass eaten by his worked cow (PDF p. 60); plain average 0.773');
INSERT INTO "volatile_solids_feeds" VALUES('ireland','grass','suckler_cows',18.8,0.92,0.774,'literature','omara2006','Table A2.3, PDF p. 57','As dairy cows (same seasonal values)');
INSERT INTO "volatile_solids_feeds" VALUES('ireland','grass','other_cattle',18.8,0.92,0.774,'literature','omara2006','Table A2.4, PDF p. 58','As dairy cows (same seasonal values)');
COMMIT;

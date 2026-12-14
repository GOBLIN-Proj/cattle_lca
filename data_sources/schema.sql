-- Data tables the code reads. Copied verbatim from cattle_database.db (cattle_lca 0.3.1, git 7522e34).
-- Column types are kept as they were (several emission factor columns are declared INTEGER but hold
-- decimals; SQLite stores them as REAL), so the rebuilt tables read back identically.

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
	"ef_methane_conversion_factor_dairy_cow"	INTEGER,
	"ef_methane_conversion_factor_steer"	INTEGER,
	"ef_methane_conversion_factor_calves"	INTEGER,
	"ef_methane_conversion_factor_bulls"	INTEGER,
	"ef_fracGASM_total_ammonia_nitrogen_pasture_range_paddock_deposition"	INTEGER,
	"ef_cpp_pasture_range_paddock_for_dairy_and_non_dairy_direct_n2o"	INTEGER,
	"ef_direct_n2o_emissions_soils"	INTEGER,
	"ef_indirect_n2o_atmospheric_deposition_to_soils_and_water"	INTEGER,
	"ef_indirect_n2o_from_leaching_and_runoff"	INTEGER,
	"ef_TAN_house_liquid"	INTEGER,
	"ef_TAN_house_solid"	INTEGER,
	"ef_TAN_storage_tank"	INTEGER,
	"ef_TAN_storage_solid"	INTEGER,
	"ef_mcf_liquid_tank"	INTEGER,
	"ef_mcf_solid_storage"	INTEGER,
	"ef_mcf_anaerobic_digestion"	INTEGER,
	"ef_n2o_direct_storage_tank_liquid"	INTEGER,
	"ef_n2o_direct_storage_tank_solid"	INTEGER,
	"ef_n2o_direct_storage_solid"	INTEGER,
	"ef_n2o_direct_storage_tank_anaerobic_digestion"	INTEGER,
	"ef_daily_spreading_none"	INTEGER,
	"ef_nh3_daily_spreading_manure"	INTEGER,
	"ef_nh3_daily_spreading_broadcast"	INTEGER,
	"ef_nh3_daily_spreading_injection"	INTEGER,
	"ef_nh3_daily_spreading_trailing_hose"	INTEGER,
	"ef_urea"	INTEGER,
	"ef_urea_and_nbpt"	INTEGER,
	"ef_fracGASF_urea_fertilisers_to_nh3_and_nox"	INTEGER,
	"ef_fracGASF_urea_and_nbpt_to_nh3_and_nox"	INTEGER,
	"ef_frac_leach_runoff"	INTEGER,
	"ef_ammonium_nitrate"	INTEGER,
	"ef_fracGASF_ammonium_fertilisers_to_nh3_and_nox"	INTEGER,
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
	"ef_nex_urine_share_intercept"	REAL
);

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
	"milk_protein_percent"	REAL
);

CREATE TABLE "grass_database" (
	"grass_genus"	TEXT,
	"forage_dry_matter_digestibility"	REAL,
	"crude_protein"	REAL,
	"gross_energy"	REAL
);

CREATE TABLE "concentrate_database" (
	"con_type"	TEXT,
	"con_dry_matter_digestibility"	REAL,
	"con_digestible_energy"	REAL,
	"con_crude_protein"	REAL,
	"gross_energy_mje_dry_matter"	REAL,
	"con_co2_e"	REAL,
	"con_po4_e"	REAL
);

CREATE TABLE "upstream_database" (
	"upstream_type"	TEXT,
	"upstream_fu"	TEXT,
	"upstream_kg_co2e"	REAL,
	"upstream_kg_po4e"	REAL,
	"upstream_kg_so2e"	REAL,
	"upstream_mje"	REAL,
	"upstream_kg_sbe"	REAL
);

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

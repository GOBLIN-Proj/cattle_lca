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
	"ef_p_per_n_excreted"	REAL,
	"ef_allocation_live_weight_energy"	REAL,
	"ef_allocation_milk_energy"	REAL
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
	"milk_protein_percent_dairy_cows"	REAL,
	"milk_protein_percent_suckler_cows"	REAL,
	"milk_fat_percent_dairy_cows"	REAL,
	"milk_fat_percent_suckler_cows"	REAL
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

CREATE TABLE "manure_store_names" (
	"old_name"	TEXT,
	"new_name"	TEXT,
	"note"	TEXT
);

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

"""
Cattle LCA Data Manager
------------------------

This module contains the LCADataManager class, which is responsible for aggregating and managing all data relevant 
to the life cycle assessment (LCA) of cattle within a specified region (Ireland). It consolidates emissions factors, 
animal characteristics, and other environmental impact parameters specific to various cattle cohorts (e.g., dairy cows, bulls, calves) 
and management practices (e.g., feeding, manure management). This centralized management supports the calculation and analysis of environmental 
impacts associated with different livestock management strategies.
"""
import warnings

from cattle_lca.resource_manager import units
from cattle_lca.resource_manager.data_loader import Loader

class LCADataManager:
    """
    The LCADataManager class is responsible for aggregating and managing all data relevant to the life cycle assessment (LCA) of 
    cattle within a specified region (Ireland). It consolidates emissions factors, animal characteristics, and other environmental 
    impact parameters specific to various cattle cohorts (e.g., dairy cows, bulls, calves) and management practices (e.g., feeding, manure management). 
    This centralized management supports the calculation and analysis of environmental impacts associated with different livestock management strategies.

    The class utilizes data from the Loader class, which provides access to country-specific information. 
    This enables the LCADataManager to provide tailored data for accurate LCA modeling. 
    Parameters such as methane conversion factors, nitrogen retention rates, and energy coefficients are organized by cattle cohort, 
    allowing for detailed and nuanced environmental impact assessments.

    Through its methods, the LCADataManager offers an interface to retrieve specific data points necessary for LCA calculations, 
    such as greenhouse gas emissions, energy use, and nutrient balances. This supports the development of sustainable cattle farming practices 
    by providing the necessary data to assess environmental impacts and identify areas for improvement.

    Attributes:
        loader_class (Loader): An instance of the Loader class to load country-specific emissions factors and animal features.
        cohorts_data (dict): A comprehensive dictionary containing various parameters for different cattle cohorts.
        grazing_type (dict): Emissions factors associated with different types of grazing environments.
        milk_density (float): The average density of milk, critical for various calculations in LCA.
        storage_MCF (dict): Methane Conversion Factors (MCF) applicable to different storage scenarios.
    
    Args:
        ef_country (str): A country identifier used to load specific datasets applicable to the given region.
    """
    def __init__(self, ef_country):

        self.loader_class = Loader(ef_country)

        self.cohorts_data = {
            "dairy_cows": {
                "gender": "female",
                "total_ammonia_nitrogen": self.loader_class.emissions_factors.get_ef_fracGASM_total_ammonia_nitrogen_pasture_range_paddock_deposition,
                "direct_n2o_emissions_factors": self.loader_class.emissions_factors.get_ef_cpp_pasture_range_paddock_for_dairy_and_non_dairy_direct_n2o,
                "atmospheric_deposition": self.loader_class.emissions_factors.get_ef_indirect_n2o_atmospheric_deposition_to_soils_and_water,
                "leaching": self.loader_class.emissions_factors.get_ef_indirect_n2o_from_leaching_and_runoff,
                "coefficient": self.loader_class.emissions_factors.get_ef_net_energy_for_maintenance_lactating_cow,
                "weight_gain": self.loader_class.animal_features.get_dairy_cows_weight_gain,
                "growth": self.loader_class.emissions_factors.get_ef_net_energy_for_growth_females,
                "mature_weight": self.loader_class.animal_features.get_mature_weight_dairy_cows,
                "pregnancy": self.loader_class.emissions_factors.get_ef_net_energy_for_pregnancy,
                "proportion_n2o_to_soils":self.loader_class.emissions_factors.get_ef_direct_n2o_emissions_soils
            },
            "suckler_cows": {
                "gender": "female",
                "total_ammonia_nitrogen": self.loader_class.emissions_factors.get_ef_fracGASM_total_ammonia_nitrogen_pasture_range_paddock_deposition,
                "direct_n2o_emissions_factors": self.loader_class.emissions_factors.get_ef_cpp_pasture_range_paddock_for_dairy_and_non_dairy_direct_n2o,
                "atmospheric_deposition": self.loader_class.emissions_factors.get_ef_indirect_n2o_atmospheric_deposition_to_soils_and_water,
                "leaching": self.loader_class.emissions_factors.get_ef_indirect_n2o_from_leaching_and_runoff,
                "coefficient": self.loader_class.emissions_factors.get_ef_net_energy_for_maintenance_lactating_cow, 
                "weight_gain": self.loader_class.animal_features.get_suckler_cows_weight_gain,
                "growth": self.loader_class.emissions_factors.get_ef_net_energy_for_growth_females,
                "mature_weight": self.loader_class.animal_features.get_mature_weight_suckler_cows,
                "pregnancy": self.loader_class.emissions_factors.get_ef_net_energy_for_pregnancy,
                "proportion_n2o_to_soils":self.loader_class.emissions_factors.get_ef_direct_n2o_emissions_soils
            },
            "bulls": {
                "gender": "male",
                "total_ammonia_nitrogen": self.loader_class.emissions_factors.get_ef_fracGASM_total_ammonia_nitrogen_pasture_range_paddock_deposition,
                "direct_n2o_emissions_factors": self.loader_class.emissions_factors.get_ef_cpp_pasture_range_paddock_for_dairy_and_non_dairy_direct_n2o,
                "atmospheric_deposition": self.loader_class.emissions_factors.get_ef_indirect_n2o_atmospheric_deposition_to_soils_and_water,
                "leaching": self.loader_class.emissions_factors.get_ef_indirect_n2o_from_leaching_and_runoff,
                "coefficient": self.loader_class.emissions_factors.get_ef_net_energy_for_maintenance_bulls,
                "weight_gain": self.loader_class.animal_features.get_bulls_weight_gain,
                "growth": self.loader_class.emissions_factors.get_ef_net_energy_for_growth_bulls,
                "mature_weight": self.loader_class.animal_features.get_mature_weight_bulls,
                "pregnancy": None,
                "proportion_n2o_to_soils":self.loader_class.emissions_factors.get_ef_direct_n2o_emissions_soils
                
            },
            
            "DxD_calves_m": {
                "gender": "male",
                "total_ammonia_nitrogen": self.loader_class.emissions_factors.get_ef_fracGASM_total_ammonia_nitrogen_pasture_range_paddock_deposition,
                "direct_n2o_emissions_factors": self.loader_class.emissions_factors.get_ef_cpp_pasture_range_paddock_for_dairy_and_non_dairy_direct_n2o,
                "atmospheric_deposition": self.loader_class.emissions_factors.get_ef_indirect_n2o_atmospheric_deposition_to_soils_and_water,
                "leaching": self.loader_class.emissions_factors.get_ef_indirect_n2o_from_leaching_and_runoff,
                "coefficient": self.loader_class.emissions_factors.get_ef_net_energy_for_maintenance_non_lactating_cow,
                "weight_gain": self.loader_class.animal_features.get_DxD_calves_m_weight_gain,
                "growth": self.loader_class.emissions_factors.get_ef_net_energy_for_growth_castrates,
                "mature_weight": self.loader_class.animal_features.get_mature_weight_bulls,
                "pregnancy": None,
                "proportion_n2o_to_soils":self.loader_class.emissions_factors.get_ef_direct_n2o_emissions_soils
            },
            "DxD_calves_f": {
                "gender":"female",
                "total_ammonia_nitrogen": self.loader_class.emissions_factors.get_ef_fracGASM_total_ammonia_nitrogen_pasture_range_paddock_deposition,
                "direct_n2o_emissions_factors": self.loader_class.emissions_factors.get_ef_cpp_pasture_range_paddock_for_dairy_and_non_dairy_direct_n2o,
                "atmospheric_deposition": self.loader_class.emissions_factors.get_ef_indirect_n2o_atmospheric_deposition_to_soils_and_water,
                "leaching": self.loader_class.emissions_factors.get_ef_indirect_n2o_from_leaching_and_runoff,
                "coefficient": self.loader_class.emissions_factors.get_ef_net_energy_for_maintenance_non_lactating_cow,
                "weight_gain": self.loader_class.animal_features.get_DxD_calves_f_weight_gain,
                "growth": self.loader_class.emissions_factors.get_ef_net_energy_for_growth_females,
                "mature_weight": self.loader_class.animal_features.get_mature_weight_dairy_cows,
                "pregnancy": None,
                "proportion_n2o_to_soils":self.loader_class.emissions_factors.get_ef_direct_n2o_emissions_soils
            },
            "DxB_calves_m": {
                "gender":"male",
                "total_ammonia_nitrogen": self.loader_class.emissions_factors.get_ef_fracGASM_total_ammonia_nitrogen_pasture_range_paddock_deposition,
                "direct_n2o_emissions_factors": self.loader_class.emissions_factors.get_ef_cpp_pasture_range_paddock_for_dairy_and_non_dairy_direct_n2o,
                "atmospheric_deposition": self.loader_class.emissions_factors.get_ef_indirect_n2o_atmospheric_deposition_to_soils_and_water,
                "leaching": self.loader_class.emissions_factors.get_ef_indirect_n2o_from_leaching_and_runoff,
                "coefficient": self.loader_class.emissions_factors.get_ef_net_energy_for_maintenance_non_lactating_cow,
                "weight_gain": self.loader_class.animal_features.get_DxB_calves_m_weight_gain,
                "growth": self.loader_class.emissions_factors.get_ef_net_energy_for_growth_castrates,
                "mature_weight": self.loader_class.animal_features.get_mature_weight_bulls,
                "pregnancy": None,
                "proportion_n2o_to_soils":self.loader_class.emissions_factors.get_ef_direct_n2o_emissions_soils
            },
            "DxB_calves_f": {
                "gender":"female",
                "total_ammonia_nitrogen": self.loader_class.emissions_factors.get_ef_fracGASM_total_ammonia_nitrogen_pasture_range_paddock_deposition,
                "direct_n2o_emissions_factors": self.loader_class.emissions_factors.get_ef_cpp_pasture_range_paddock_for_dairy_and_non_dairy_direct_n2o,
                "atmospheric_deposition": self.loader_class.emissions_factors.get_ef_indirect_n2o_atmospheric_deposition_to_soils_and_water,
                "leaching": self.loader_class.emissions_factors.get_ef_indirect_n2o_from_leaching_and_runoff,
                "coefficient": self.loader_class.emissions_factors.get_ef_net_energy_for_maintenance_non_lactating_cow,
                "weight_gain": self.loader_class.animal_features.get_DxB_calves_f_weight_gain,
                "growth": self.loader_class.emissions_factors.get_ef_net_energy_for_growth_females,
                "mature_weight": self.mature_weight_average,
                "pregnancy": None,
                "proportion_n2o_to_soils":self.loader_class.emissions_factors.get_ef_direct_n2o_emissions_soils
            },
            "BxB_calves_m": {
                "gender":"male",
                "total_ammonia_nitrogen": self.loader_class.emissions_factors.get_ef_fracGASM_total_ammonia_nitrogen_pasture_range_paddock_deposition,
                "direct_n2o_emissions_factors": self.loader_class.emissions_factors.get_ef_cpp_pasture_range_paddock_for_dairy_and_non_dairy_direct_n2o,
                "atmospheric_deposition": self.loader_class.emissions_factors.get_ef_indirect_n2o_atmospheric_deposition_to_soils_and_water,
                "leaching": self.loader_class.emissions_factors.get_ef_indirect_n2o_from_leaching_and_runoff,
                "coefficient": self.loader_class.emissions_factors.get_ef_net_energy_for_maintenance_non_lactating_cow,
                "weight_gain": self.loader_class.animal_features.get_BxB_calves_m_weight_gain,
                "growth": self.loader_class.emissions_factors.get_ef_net_energy_for_growth_castrates,
                "mature_weight": self.loader_class.animal_features.get_mature_weight_bulls,
                "pregnancy": None,
                "proportion_n2o_to_soils":self.loader_class.emissions_factors.get_ef_direct_n2o_emissions_soils
            },
            "BxB_calves_f": {
                "gender":"female",
                "total_ammonia_nitrogen": self.loader_class.emissions_factors.get_ef_fracGASM_total_ammonia_nitrogen_pasture_range_paddock_deposition,
                "direct_n2o_emissions_factors": self.loader_class.emissions_factors.get_ef_cpp_pasture_range_paddock_for_dairy_and_non_dairy_direct_n2o,
                "atmospheric_deposition": self.loader_class.emissions_factors.get_ef_indirect_n2o_atmospheric_deposition_to_soils_and_water,
                "leaching": self.loader_class.emissions_factors.get_ef_indirect_n2o_from_leaching_and_runoff,
                "coefficient": self.loader_class.emissions_factors.get_ef_net_energy_for_maintenance_non_lactating_cow,
                "weight_gain": self.loader_class.animal_features.get_BxB_calves_f_weight_gain,
                "growth": self.loader_class.emissions_factors.get_ef_net_energy_for_growth_females,
                "mature_weight": self.loader_class.animal_features.get_mature_weight_suckler_cows,
                "pregnancy": None,
                "proportion_n2o_to_soils":self.loader_class.emissions_factors.get_ef_direct_n2o_emissions_soils
            },
            "DxD_heifers_less_2_yr": {
                "gender":"female",
                "total_ammonia_nitrogen": self.loader_class.emissions_factors.get_ef_fracGASM_total_ammonia_nitrogen_pasture_range_paddock_deposition,
                "direct_n2o_emissions_factors": self.loader_class.emissions_factors.get_ef_cpp_pasture_range_paddock_for_dairy_and_non_dairy_direct_n2o,
                "atmospheric_deposition": self.loader_class.emissions_factors.get_ef_indirect_n2o_atmospheric_deposition_to_soils_and_water,
                "leaching": self.loader_class.emissions_factors.get_ef_indirect_n2o_from_leaching_and_runoff,
                "coefficient": self.loader_class.emissions_factors.get_ef_net_energy_for_maintenance_non_lactating_cow,
                "weight_gain": self.loader_class.animal_features.get_DxD_heifers_less_2_yr_weight_gain,
                "growth": self.loader_class.emissions_factors.get_ef_net_energy_for_growth_females,
                "mature_weight": self.loader_class.animal_features.get_mature_weight_dairy_cows,
                "pregnancy": None,
                "proportion_n2o_to_soils":self.loader_class.emissions_factors.get_ef_direct_n2o_emissions_soils
            },
            "DxD_steers_less_2_yr": {
                "gender":"male",
                "total_ammonia_nitrogen": self.loader_class.emissions_factors.get_ef_fracGASM_total_ammonia_nitrogen_pasture_range_paddock_deposition,
                "direct_n2o_emissions_factors": self.loader_class.emissions_factors.get_ef_cpp_pasture_range_paddock_for_dairy_and_non_dairy_direct_n2o,
                "atmospheric_deposition": self.loader_class.emissions_factors.get_ef_indirect_n2o_atmospheric_deposition_to_soils_and_water,
                "leaching": self.loader_class.emissions_factors.get_ef_indirect_n2o_from_leaching_and_runoff,
                "coefficient": self.loader_class.emissions_factors.get_ef_net_energy_for_maintenance_non_lactating_cow,
                "weight_gain": self.loader_class.animal_features.get_DxD_steers_less_2_yr_weight_gain,
                "growth": self.loader_class.emissions_factors.get_ef_net_energy_for_growth_castrates,
                "mature_weight": self.loader_class.animal_features.get_mature_weight_bulls,
                "pregnancy": None,
                "proportion_n2o_to_soils":self.loader_class.emissions_factors.get_ef_direct_n2o_emissions_soils
            },
            "DxB_heifers_less_2_yr": {
                "gender":"female",
                "total_ammonia_nitrogen": self.loader_class.emissions_factors.get_ef_fracGASM_total_ammonia_nitrogen_pasture_range_paddock_deposition,
                "direct_n2o_emissions_factors": self.loader_class.emissions_factors.get_ef_cpp_pasture_range_paddock_for_dairy_and_non_dairy_direct_n2o,
                "atmospheric_deposition": self.loader_class.emissions_factors.get_ef_indirect_n2o_atmospheric_deposition_to_soils_and_water,
                "leaching": self.loader_class.emissions_factors.get_ef_indirect_n2o_from_leaching_and_runoff,
                "coefficient": self.loader_class.emissions_factors.get_ef_net_energy_for_maintenance_non_lactating_cow,
                "weight_gain": self.loader_class.animal_features.get_DxB_heifers_less_2_yr_weight_gain,
                "growth": self.loader_class.emissions_factors.get_ef_net_energy_for_growth_females,
                "mature_weight": self.mature_weight_average,
                "pregnancy": None,
                "proportion_n2o_to_soils":self.loader_class.emissions_factors.get_ef_direct_n2o_emissions_soils
            },
            "DxB_steers_less_2_yr": {
                "gender":"male",
                "total_ammonia_nitrogen": self.loader_class.emissions_factors.get_ef_fracGASM_total_ammonia_nitrogen_pasture_range_paddock_deposition,
                "direct_n2o_emissions_factors": self.loader_class.emissions_factors.get_ef_cpp_pasture_range_paddock_for_dairy_and_non_dairy_direct_n2o,
                "atmospheric_deposition": self.loader_class.emissions_factors.get_ef_indirect_n2o_atmospheric_deposition_to_soils_and_water,
                "leaching": self.loader_class.emissions_factors.get_ef_indirect_n2o_from_leaching_and_runoff,
                "coefficient": self.loader_class.emissions_factors.get_ef_net_energy_for_maintenance_non_lactating_cow,
                "weight_gain": self.loader_class.animal_features.get_DxB_steers_less_2_yr_weight_gain,
                "growth": self.loader_class.emissions_factors.get_ef_net_energy_for_growth_castrates,
                "mature_weight": self.loader_class.animal_features.get_mature_weight_bulls,
                "pregnancy": None,
                "proportion_n2o_to_soils":self.loader_class.emissions_factors.get_ef_direct_n2o_emissions_soils

            },
            "BxB_heifers_less_2_yr": {
                "gender":"female",
                "total_ammonia_nitrogen": self.loader_class.emissions_factors.get_ef_fracGASM_total_ammonia_nitrogen_pasture_range_paddock_deposition,
                "direct_n2o_emissions_factors": self.loader_class.emissions_factors.get_ef_cpp_pasture_range_paddock_for_dairy_and_non_dairy_direct_n2o,
                "atmospheric_deposition": self.loader_class.emissions_factors.get_ef_indirect_n2o_atmospheric_deposition_to_soils_and_water,
                "leaching": self.loader_class.emissions_factors.get_ef_indirect_n2o_from_leaching_and_runoff,
                "coefficient": self.loader_class.emissions_factors.get_ef_net_energy_for_maintenance_non_lactating_cow,
                "weight_gain": self.loader_class.animal_features.get_BxB_heifers_less_2_yr_weight_gain,
                "growth": self.loader_class.emissions_factors.get_ef_net_energy_for_growth_females,
                "mature_weight": self.loader_class.animal_features.get_mature_weight_suckler_cows,
                "pregnancy": None,
                "proportion_n2o_to_soils":self.loader_class.emissions_factors.get_ef_direct_n2o_emissions_soils
            },
            "BxB_steers_less_2_yr": {
                "gender":"male",
                "total_ammonia_nitrogen": self.loader_class.emissions_factors.get_ef_fracGASM_total_ammonia_nitrogen_pasture_range_paddock_deposition,
                "direct_n2o_emissions_factors": self.loader_class.emissions_factors.get_ef_cpp_pasture_range_paddock_for_dairy_and_non_dairy_direct_n2o,
                "atmospheric_deposition": self.loader_class.emissions_factors.get_ef_indirect_n2o_atmospheric_deposition_to_soils_and_water,
                "leaching": self.loader_class.emissions_factors.get_ef_indirect_n2o_from_leaching_and_runoff,
                "coefficient": self.loader_class.emissions_factors.get_ef_net_energy_for_maintenance_non_lactating_cow,
                "weight_gain": self.loader_class.animal_features.get_BxB_steers_less_2_yr_weight_gain,
                "growth": self.loader_class.emissions_factors.get_ef_net_energy_for_growth_castrates,
                "mature_weight": self.loader_class.animal_features.get_mature_weight_bulls,
                "pregnancy": None,
                "proportion_n2o_to_soils":self.loader_class.emissions_factors.get_ef_direct_n2o_emissions_soils
            },
            "DxD_heifers_more_2_yr": {
                "gender":"female",
                "total_ammonia_nitrogen": self.loader_class.emissions_factors.get_ef_fracGASM_total_ammonia_nitrogen_pasture_range_paddock_deposition,
                "direct_n2o_emissions_factors": self.loader_class.emissions_factors.get_ef_cpp_pasture_range_paddock_for_dairy_and_non_dairy_direct_n2o,
                "atmospheric_deposition": self.loader_class.emissions_factors.get_ef_indirect_n2o_atmospheric_deposition_to_soils_and_water,
                "leaching": self.loader_class.emissions_factors.get_ef_indirect_n2o_from_leaching_and_runoff,
                "coefficient": self.loader_class.emissions_factors.get_ef_net_energy_for_maintenance_non_lactating_cow,
                "weight_gain": self.loader_class.animal_features.get_DxD_heifers_more_2_yr_weight_gain,
                "growth": self.loader_class.emissions_factors.get_ef_net_energy_for_growth_females,
                "mature_weight": self.loader_class.animal_features.get_mature_weight_dairy_cows,
                "pregnancy": None,
                "proportion_n2o_to_soils":self.loader_class.emissions_factors.get_ef_direct_n2o_emissions_soils
            },
            "DxD_steers_more_2_yr": {
                "gender":"male",
                "total_ammonia_nitrogen": self.loader_class.emissions_factors.get_ef_fracGASM_total_ammonia_nitrogen_pasture_range_paddock_deposition,
                "direct_n2o_emissions_factors": self.loader_class.emissions_factors.get_ef_cpp_pasture_range_paddock_for_dairy_and_non_dairy_direct_n2o,
                "atmospheric_deposition": self.loader_class.emissions_factors.get_ef_indirect_n2o_atmospheric_deposition_to_soils_and_water,
                "leaching": self.loader_class.emissions_factors.get_ef_indirect_n2o_from_leaching_and_runoff,
                "coefficient": self.loader_class.emissions_factors.get_ef_net_energy_for_maintenance_non_lactating_cow,
                "weight_gain": self.loader_class.animal_features.get_DxD_steers_more_2_yr_weight_gain,
                "growth": self.loader_class.emissions_factors.get_ef_net_energy_for_growth_castrates,
                "mature_weight": self.loader_class.animal_features.get_mature_weight_bulls,
                "pregnancy": None,
                "proportion_n2o_to_soils":self.loader_class.emissions_factors.get_ef_direct_n2o_emissions_soils
            },
            "DxB_heifers_more_2_yr": {
                "gender":"female",
                "total_ammonia_nitrogen": self.loader_class.emissions_factors.get_ef_fracGASM_total_ammonia_nitrogen_pasture_range_paddock_deposition,
                "direct_n2o_emissions_factors": self.loader_class.emissions_factors.get_ef_cpp_pasture_range_paddock_for_dairy_and_non_dairy_direct_n2o,
                "atmospheric_deposition": self.loader_class.emissions_factors.get_ef_indirect_n2o_atmospheric_deposition_to_soils_and_water,
                "leaching": self.loader_class.emissions_factors.get_ef_indirect_n2o_from_leaching_and_runoff,
                "coefficient": self.loader_class.emissions_factors.get_ef_net_energy_for_maintenance_non_lactating_cow,
                "weight_gain": self.loader_class.animal_features.get_DxB_heifers_more_2_yr_weight_gain,
                "growth": self.loader_class.emissions_factors.get_ef_net_energy_for_growth_females,
                "mature_weight": self.mature_weight_average,
                "pregnancy": None,
                "proportion_n2o_to_soils":self.loader_class.emissions_factors.get_ef_direct_n2o_emissions_soils
            },
            "DxB_steers_more_2_yr": {
                "gender":"male",
                "total_ammonia_nitrogen": self.loader_class.emissions_factors.get_ef_fracGASM_total_ammonia_nitrogen_pasture_range_paddock_deposition,
                "direct_n2o_emissions_factors": self.loader_class.emissions_factors.get_ef_cpp_pasture_range_paddock_for_dairy_and_non_dairy_direct_n2o,
                "atmospheric_deposition": self.loader_class.emissions_factors.get_ef_indirect_n2o_atmospheric_deposition_to_soils_and_water,
                "leaching": self.loader_class.emissions_factors.get_ef_indirect_n2o_from_leaching_and_runoff,
                "coefficient": self.loader_class.emissions_factors.get_ef_net_energy_for_maintenance_non_lactating_cow,
                "weight_gain": self.loader_class.animal_features.get_DxB_steers_more_2_yr_weight_gain,
                "growth": self.loader_class.emissions_factors.get_ef_net_energy_for_growth_castrates,
                "mature_weight": self.loader_class.animal_features.get_mature_weight_bulls,
                "pregnancy": None,
                "proportion_n2o_to_soils":self.loader_class.emissions_factors.get_ef_direct_n2o_emissions_soils
            },
            "BxB_heifers_more_2_yr": {
                "gender":"female",
                "total_ammonia_nitrogen": self.loader_class.emissions_factors.get_ef_fracGASM_total_ammonia_nitrogen_pasture_range_paddock_deposition,
                "direct_n2o_emissions_factors": self.loader_class.emissions_factors.get_ef_cpp_pasture_range_paddock_for_dairy_and_non_dairy_direct_n2o,
                "atmospheric_deposition": self.loader_class.emissions_factors.get_ef_indirect_n2o_atmospheric_deposition_to_soils_and_water,
                "leaching": self.loader_class.emissions_factors.get_ef_indirect_n2o_from_leaching_and_runoff,
                "coefficient": self.loader_class.emissions_factors.get_ef_net_energy_for_maintenance_non_lactating_cow,
                "weight_gain": self.loader_class.animal_features.get_BxB_heifers_more_2_yr_weight_gain,
                "growth": self.loader_class.emissions_factors.get_ef_net_energy_for_growth_females,
                "mature_weight": self.loader_class.animal_features.get_mature_weight_suckler_cows,
                "pregnancy": None,
                "proportion_n2o_to_soils":self.loader_class.emissions_factors.get_ef_direct_n2o_emissions_soils
            },
            "BxB_steers_more_2_yr": {
                "gender":"male",
                "total_ammonia_nitrogen": self.loader_class.emissions_factors.get_ef_fracGASM_total_ammonia_nitrogen_pasture_range_paddock_deposition,
                "direct_n2o_emissions_factors": self.loader_class.emissions_factors.get_ef_cpp_pasture_range_paddock_for_dairy_and_non_dairy_direct_n2o,
                "atmospheric_deposition": self.loader_class.emissions_factors.get_ef_indirect_n2o_atmospheric_deposition_to_soils_and_water,
                "leaching": self.loader_class.emissions_factors.get_ef_indirect_n2o_from_leaching_and_runoff,
                "coefficient": self.loader_class.emissions_factors.get_ef_net_energy_for_maintenance_non_lactating_cow,
                "weight_gain": self.loader_class.animal_features.get_BxB_steers_more_2_yr_weight_gain,
                "growth": self.loader_class.emissions_factors.get_ef_net_energy_for_growth_castrates,
                "mature_weight": self.loader_class.animal_features.get_mature_weight_bulls,
                "pregnancy": None,
                "proportion_n2o_to_soils":self.loader_class.emissions_factors.get_ef_direct_n2o_emissions_soils
            },
            "DxD_heifers_more_2_yr": {
                "gender":"female",
                "total_ammonia_nitrogen": self.loader_class.emissions_factors.get_ef_fracGASM_total_ammonia_nitrogen_pasture_range_paddock_deposition,
                "direct_n2o_emissions_factors": self.loader_class.emissions_factors.get_ef_cpp_pasture_range_paddock_for_dairy_and_non_dairy_direct_n2o,
                "atmospheric_deposition": self.loader_class.emissions_factors.get_ef_indirect_n2o_atmospheric_deposition_to_soils_and_water,
                "leaching": self.loader_class.emissions_factors.get_ef_indirect_n2o_from_leaching_and_runoff,
                "coefficient": self.loader_class.emissions_factors.get_ef_net_energy_for_maintenance_non_lactating_cow,
                "weight_gain": self.loader_class.animal_features.get_DxD_heifers_more_2_yr_weight_gain,
                "growth": self.loader_class.emissions_factors.get_ef_net_energy_for_growth_females,
                "mature_weight": self.loader_class.animal_features.get_mature_weight_dairy_cows,
                "pregnancy": None,
                "proportion_n2o_to_soils":self.loader_class.emissions_factors.get_ef_direct_n2o_emissions_soils
            },
            "DxD_steers_more_2_yr": {
                "gender":"male",
                "total_ammonia_nitrogen": self.loader_class.emissions_factors.get_ef_fracGASM_total_ammonia_nitrogen_pasture_range_paddock_deposition,
                "direct_n2o_emissions_factors": self.loader_class.emissions_factors.get_ef_cpp_pasture_range_paddock_for_dairy_and_non_dairy_direct_n2o,
                "atmospheric_deposition": self.loader_class.emissions_factors.get_ef_indirect_n2o_atmospheric_deposition_to_soils_and_water,
                "leaching": self.loader_class.emissions_factors.get_ef_indirect_n2o_from_leaching_and_runoff,
                "coefficient": self.loader_class.emissions_factors.get_ef_net_energy_for_maintenance_non_lactating_cow,
                "weight_gain": self.loader_class.animal_features.get_DxD_steers_more_2_yr_weight_gain,
                "growth": self.loader_class.emissions_factors.get_ef_net_energy_for_growth_castrates,
                "mature_weight": self.loader_class.animal_features.get_mature_weight_bulls,
                "pregnancy": None,
                "proportion_n2o_to_soils":self.loader_class.emissions_factors.get_ef_direct_n2o_emissions_soils
            },
            "DxB_heifers_more_2_yr": {
                "gender":"female",
                "total_ammonia_nitrogen": self.loader_class.emissions_factors.get_ef_fracGASM_total_ammonia_nitrogen_pasture_range_paddock_deposition,
                "direct_n2o_emissions_factors": self.loader_class.emissions_factors.get_ef_cpp_pasture_range_paddock_for_dairy_and_non_dairy_direct_n2o,
                "atmospheric_deposition": self.loader_class.emissions_factors.get_ef_indirect_n2o_atmospheric_deposition_to_soils_and_water,
                "leaching": self.loader_class.emissions_factors.get_ef_indirect_n2o_from_leaching_and_runoff,
                "coefficient": self.loader_class.emissions_factors.get_ef_net_energy_for_maintenance_non_lactating_cow,
                "weight_gain": self.loader_class.animal_features.get_DxB_heifers_more_2_yr_weight_gain,
                "growth": self.loader_class.emissions_factors.get_ef_net_energy_for_growth_females,
                "mature_weight": self.mature_weight_average,
                "pregnancy": None,
                "proportion_n2o_to_soils":self.loader_class.emissions_factors.get_ef_direct_n2o_emissions_soils

            },
            "DxB_steers_more_2_yr": {
                "gender":"male",
                "total_ammonia_nitrogen": self.loader_class.emissions_factors.get_ef_fracGASM_total_ammonia_nitrogen_pasture_range_paddock_deposition,
                "direct_n2o_emissions_factors": self.loader_class.emissions_factors.get_ef_cpp_pasture_range_paddock_for_dairy_and_non_dairy_direct_n2o,
                "atmospheric_deposition": self.loader_class.emissions_factors.get_ef_indirect_n2o_atmospheric_deposition_to_soils_and_water,
                "leaching": self.loader_class.emissions_factors.get_ef_indirect_n2o_from_leaching_and_runoff,
                "coefficient": self.loader_class.emissions_factors.get_ef_net_energy_for_maintenance_non_lactating_cow,
                "weight_gain": self.loader_class.animal_features.get_DxB_steers_more_2_yr_weight_gain,
                "growth": self.loader_class.emissions_factors.get_ef_net_energy_for_growth_castrates,
                "mature_weight": self.loader_class.animal_features.get_mature_weight_bulls,
                "pregnancy": None,
                "proportion_n2o_to_soils":self.loader_class.emissions_factors.get_ef_direct_n2o_emissions_soils
            },
            "BxB_heifers_more_2_yr": {
                "gender":"female",
                "total_ammonia_nitrogen": self.loader_class.emissions_factors.get_ef_fracGASM_total_ammonia_nitrogen_pasture_range_paddock_deposition,
                "direct_n2o_emissions_factors": self.loader_class.emissions_factors.get_ef_cpp_pasture_range_paddock_for_dairy_and_non_dairy_direct_n2o,
                "atmospheric_deposition": self.loader_class.emissions_factors.get_ef_indirect_n2o_atmospheric_deposition_to_soils_and_water,
                "leaching": self.loader_class.emissions_factors.get_ef_indirect_n2o_from_leaching_and_runoff,
                "coefficient": self.loader_class.emissions_factors.get_ef_net_energy_for_maintenance_non_lactating_cow,
                "weight_gain": self.loader_class.animal_features.get_BxB_heifers_more_2_yr_weight_gain,
                "growth": self.loader_class.emissions_factors.get_ef_net_energy_for_growth_females,
                "mature_weight": self.loader_class.animal_features.get_mature_weight_suckler_cows,
                "pregnancy": None,
                "proportion_n2o_to_soils":self.loader_class.emissions_factors.get_ef_direct_n2o_emissions_soils
            },
            "BxB_steers_more_2_yr": {
                "gender":"male",   
                "total_ammonia_nitrogen": self.loader_class.emissions_factors.get_ef_fracGASM_total_ammonia_nitrogen_pasture_range_paddock_deposition,
                "direct_n2o_emissions_factors": self.loader_class.emissions_factors.get_ef_cpp_pasture_range_paddock_for_dairy_and_non_dairy_direct_n2o,
                "atmospheric_deposition": self.loader_class.emissions_factors.get_ef_indirect_n2o_atmospheric_deposition_to_soils_and_water,
                "leaching": self.loader_class.emissions_factors.get_ef_indirect_n2o_from_leaching_and_runoff,
                "coefficient": self.loader_class.emissions_factors.get_ef_net_energy_for_maintenance_non_lactating_cow,
                "weight_gain": self.loader_class.animal_features.get_BxB_steers_more_2_yr_weight_gain,
                "growth": self.loader_class.emissions_factors.get_ef_net_energy_for_growth_castrates,
                "mature_weight": self.loader_class.animal_features.get_mature_weight_bulls,
                "pregnancy": None,
                "proportion_n2o_to_soils":self.loader_class.emissions_factors.get_ef_direct_n2o_emissions_soils
            }

        }

        self.grazing_type = {
            "pasture": self.loader_class.emissions_factors.get_ef_feeding_situation_pasture,
            "large area": self.loader_class.emissions_factors.get_ef_feeding_situation_large_area,
            "stall": self.loader_class.emissions_factors.get_ef_feeding_situation_stall,
        }


        self.milk_density = units.MILK_KG_PER_LITRE  # kg/l


        self.storage_MCF = {
            "tank_liquid_covered": self.loader_class.emissions_factors.get_ef_mcf_liquid_tank,
            "tank_liquid_uncovered": self.loader_class.emissions_factors.get_ef_mcf_liquid_tank,
            "solid": self.loader_class.emissions_factors.get_ef_mcf_solid_storage,
            "biodigester": self.loader_class.emissions_factors.get_ef_mcf_anaerobic_digestion,
            # 21% for pit and deep bedding alike (NID 2026 p. 176)
            "pit storage": self.loader_class.emissions_factors.get_ef_mcf_liquid_tank,
            "deep bedding": self.loader_class.emissions_factors.get_ef_mcf_liquid_tank,
            "cattle_nid_default": self.loader_class.emissions_factors.get_ef_mcf_liquid_tank,
        }


    def mature_weight_average(self):
        """
        Calculates the average mature weight of dairy and suckler cows. This is used for cohorts where specific mature weight data is not available.
        
        Returns:
            float: The average mature weight of dairy and suckler cows.
        """
        return (self.loader_class.animal_features.get_mature_weight_suckler_cows() + self.loader_class.animal_features.get_mature_weight_dairy_cows()) / 2
    

    def get_cohort_keys(self):
        """
        Retrieves the keys (names) of all cattle cohorts available in the data.
        
        Returns:
            list: A list of all cattle cohort names.
        """
        return self.cohorts_data.keys()
    

    def get_cohort_parameter(self, cohort, parameter):
        """
        Retrieves a specific parameter value for a given cattle cohort.

        Args:
            cohort (str): The name of the cattle cohort.
            parameter (str): The parameter to retrieve from the cohort data.
        
        Returns:
            Various: The value of the requested parameter for the specified cohort.
        """
        return self.cohorts_data[cohort][parameter]
    

    def get_grazing_type(self, grazing_type):
        """
        Retrieves the coefficient for a specific type of grazing.

        Args:
            grazing_type (str): The type of grazing (e.g., 'pasture', 'large area').
        
        Returns:
            float: The coefficient associated with the specified type of grazing.
        """
        return self.grazing_type[grazing_type]
    

    def get_milk_density(self):
        """
        Retrieves the density of milk.

        Returns:
            float: The density of milk in kg/l.
        """
        return self.milk_density
    

    def get_milk_protein_percent(self, cohort):
        """
        Retrieves the default milk protein content, used when an animal has no milk_protein input.

        Args:
            cohort (str): The cohort. Suckler cows have their own value; any other cohort gets the dairy value.

        Returns:
            float: Milk protein content (% of milk). Dairy: Annex 3.3 Table 3.3.J (ii), 2020; suckler: O'Mara (2006).
        """
        features = self.loader_class.animal_features
        if cohort == "suckler_cows":
            return features.get_milk_protein_percent_suckler_cows()
        return features.get_milk_protein_percent_dairy_cows()

    def get_milk_fat_percent(self, cohort):
        """
        Retrieves the default milk fat content, used when an animal has no milk_fat input.

        Args:
            cohort (str): The cohort. Suckler cows have their own value; any other cohort gets the dairy value.

        Returns:
            float: Milk fat content (% of milk). Dairy: NID 2026 Annex 3.3 Table 3.3.J (ii), 2020; suckler: O'Mara (2006).
        """
        features = self.loader_class.animal_features
        if cohort == "suckler_cows":
            return features.get_milk_fat_percent_suckler_cows()
        return features.get_milk_fat_percent_dairy_cows()

    def get_prp_n2o_cattle_urine(self):
        """
        Retrieves: EF3, direct N2O from urine N deposited by grazing cattle (kg N2O-N (kg N)-1); NID 2026 Table 5.6, p. 183 (Krol et al. 2016).

        Returns:
            float: The value.
        """
        return self.loader_class.emissions_factors.get_ef_prp_n2o_cattle_urine()

    def get_prp_n2o_cattle_dung(self):
        """
        Retrieves: EF3, direct N2O from dung N deposited by grazing cattle (kg N2O-N (kg N)-1); NID 2026 Table 5.6, p. 183 (Krol et al. 2016).

        Returns:
            float: The value.
        """
        return self.loader_class.emissions_factors.get_ef_prp_n2o_cattle_dung()

    def get_nex_dung_n_per_kg_dmi_dairy(self):
        """
        Retrieves: Dairy cows: N in dung per kg dry matter eaten (kg N (kg DM)-1); NID 2026 Annex 3.3.E, p. 366 (Burke et al. 2008).

        Returns:
            float: The value.
        """
        return self.loader_class.emissions_factors.get_ef_nex_dung_n_per_kg_dmi_dairy()

    def get_nex_urine_share_diet_n_slope(self):
        """
        Retrieves: Other cattle: urine share of N excreted = slope x % N in diet + intercept ((% N in diet)-1); NID 2026 Annex 3.3.E, p. 366 (De Prado et al. 2006).

        Returns:
            float: The value.
        """
        return self.loader_class.emissions_factors.get_ef_nex_urine_share_diet_n_slope()

    def get_nex_urine_share_intercept(self):
        """
        Retrieves: Other cattle: urine share of N excreted = slope x % N in diet + intercept (dimensionless); NID 2026 Annex 3.3.E, p. 366 (De Prado et al. 2006).

        Returns:
            float: The value.
        """
        return self.loader_class.emissions_factors.get_ef_nex_urine_share_intercept()

    def get_nex_gross_energy_per_kg_dm(self):
        """
        Retrieves the gross energy per kg dietary dry matter used for N intake (NID 2026 Annex 3.3.E, Eq 10.32).

        Returns:
            float: MJ per kg dry matter.
        """
        return self.loader_class.emissions_factors.get_ef_nex_gross_energy_per_kg_dm()

    def get_nex_protein_to_n(self):
        """
        Retrieves the conversion from protein to N (NID 2026 Annex 3.3.E, Eq 10.32 and 10.33).

        Returns:
            float: kg protein per kg N.
        """
        return self.loader_class.emissions_factors.get_ef_nex_protein_to_n()

    def get_nex_milk_protein_to_n(self):
        """
        Retrieves the conversion from milk protein to milk N (NID 2026 Annex 3.3.E, Eq 10.33).

        Returns:
            float: kg protein per kg N.
        """
        return self.loader_class.emissions_factors.get_ef_nex_milk_protein_to_n()

    def get_nex_gain_protein_coefficients(self):
        """
        Retrieves the constants a and b of the weight-gain protein term (a - b x NEg/WG), in g protein per kg gain
        (NID 2026 Annex 3.3.E, Eq 10.33; NRC 1996 Eq 3-8).

        Returns:
            tuple: (a, b).
        """
        ef = self.loader_class.emissions_factors
        return ef.get_ef_nex_gain_protein_intercept(), ef.get_ef_nex_gain_protein_neg_slope()

    def get_rem_coefficients(self):
        """
        Retrieves the coefficients a, b, c, d of REM = a - b x DE + c x DE^2 - d / DE (IPCC Eq 10.14), powers of ten applied.

        Returns:
            tuple: (a, b, c, d).
        """
        ef = self.loader_class.emissions_factors
        return (
            ef.get_ef_rem_constant(),
            ef.get_ef_rem_de_slope() * units.PER_THOUSAND,
            ef.get_ef_rem_de_squared() * units.PER_HUNDRED_THOUSAND,
            ef.get_ef_rem_de_inverse(),
        )

    def get_reg_coefficients(self):
        """
        Retrieves the coefficients a, b, c, d of REG = a - b x DE + c x DE^2 - d / DE (IPCC Eq 10.15), powers of ten applied.

        Returns:
            tuple: (a, b, c, d).
        """
        ef = self.loader_class.emissions_factors
        return (
            ef.get_ef_reg_constant(),
            ef.get_ef_reg_de_slope() * units.PER_THOUSAND,
            ef.get_ef_reg_de_squared() * units.PER_HUNDRED_THOUSAND,
            ef.get_ef_reg_de_inverse(),
        )

    def get_metabolic_weight_exponent(self):
        """
        Retrieves the exponent on live weight (IPCC Eq 10.3) and on relative weight (Eq 10.6).

        Returns:
            float: dimensionless.
        """
        return self.loader_class.emissions_factors.get_ef_metabolic_weight_exponent()

    def get_neg_coefficients(self):
        """
        Retrieves the coefficient and the weight-gain exponent of net energy for growth (IPCC Eq 10.6).

        Returns:
            tuple: (coefficient, exponent).
        """
        ef = self.loader_class.emissions_factors
        return ef.get_ef_neg_coefficient(), ef.get_ef_neg_gain_exponent()

    def get_nel_coefficients(self):
        """
        Retrieves the constant and the milk fat coefficient of net energy for lactation (IPCC Eq 10.8).

        Returns:
            tuple: (constant, fat coefficient), MJ per kg milk.
        """
        ef = self.loader_class.emissions_factors
        return ef.get_ef_nel_constant(), ef.get_ef_nel_fat_slope()

    def get_vs_urinary_energy_fraction(self):
        """
        Retrieves UE, the share of gross energy lost in urine (IPCC Eq 10.24).

        Returns:
            float: fraction of GE.
        """
        return self.loader_class.emissions_factors.get_ef_vs_urinary_energy_fraction()

    def get_vs_ash_fraction(self):
        """
        Retrieves ASH, the ash content of manure (IPCC Eq 10.24).

        Returns:
            float: fraction of dry matter intake.
        """
        return self.loader_class.emissions_factors.get_ef_vs_ash_fraction()

    def get_vs_gross_energy_per_kg_dm(self):
        """
        Retrieves the gross energy per kg dietary dry matter used for volatile solids (IPCC Eq 10.24).

        Returns:
            float: MJ per kg dry matter.
        """
        return self.loader_class.emissions_factors.get_ef_vs_gross_energy_per_kg_dm()

    def get_manure_b0(self, cohort):
        """
        Retrieves B0, the maximum methane from manure (IPCC Eq 10.23): one value for dairy cows, one for all other
        cattle.

        Args:
            cohort (str): The cohort name.

        Returns:
            float: m3 CH4 per kg volatile solids.
        """
        ef = self.loader_class.emissions_factors
        if cohort == "dairy_cows":
            return ef.get_ef_manure_b0_dairy_cows()
        return ef.get_ef_manure_b0_other_cattle()

    def get_methane_conversion_factor(self, cohort, milk_kg_per_year=0, diet=None):
        """
        Retrieves Ym, the share of feed energy lost as enteric CH4 (IPCC 2019 Table 10.12).

        Dairy cows: by milk yield, with one value under, within and over the limits of the table. All other cattle: good
        quality forage, whatever their milk.

        Args:
            cohort (str): The cohort name.
            milk_kg_per_year (float): Milk per cow (kg a year); used for dairy cows only.
            diet (str): A diet of the table other than the default, for example "low_quality_forage" (optional).

        Returns:
            float: fraction of gross energy.
        """
        factors = self.loader_class.methane_conversion_factors
        if cohort == "dairy_cows":
            return factors.get_factor("dairy_cows", factors.get_milk_level(milk_kg_per_year), diet)
        return factors.get_factor("other_cattle", diet=diet)

    def get_volatile_solids_feed(self, feed, cohort):
        """
        Retrieves the values used for volatile solids of a feed eaten by a cohort (O'Mara 2006).

        Args:
            feed (str): "silage", "concentrate" or "grass".
            cohort (str): The cohort name; every cohort but dairy and suckler cows reads the "other_cattle" row.

        Returns:
            tuple: (gross energy in MJ per kg dry matter, organic matter content, organic matter digestibility).
        """
        group = cohort if cohort in ("dairy_cows", "suckler_cows") else "other_cattle"
        return self.loader_class.volatile_solids_feeds.get_feed(feed, group)

    def get_mcf_pasture(self):
        """
        Retrieves the methane conversion factor for dung deposited at pasture.

        Returns:
            float: fraction.
        """
        return self.loader_class.emissions_factors.get_ef_mcf_pasture()

    def get_tan_fraction_of_n(self):
        """
        Retrieves the ammoniacal N (TAN) share of N.

        Returns:
            float: kg TAN per kg N.
        """
        return self.loader_class.emissions_factors.get_ef_tan_fraction_of_n()

    def get_ratio_n2_to_n2o_manure_storage(self):
        """
        Retrieves the N2 lost from stored manure per kg of its direct N2O. IPCC 2019 Refinement method (Eq 10.34b and
        Table 10.23, both new in 2019; the 2006 Guidelines have no such factor).

        Returns:
            float: kg N2-N (kg N2O-N)-1.
        """
        return self.loader_class.emissions_factors.get_ratio_n2_to_n2o_manure_storage()

    def get_p_per_n_excreted(self):
        """
        Retrieves the workbook's 1.8/5 per kg N excreted. It is kg P2O5 per kg N (S.I. 605/2017, Schedule 2 Table 7),
        not P; not used since 0.4.0 (see get_p_excreted_per_head).

        Returns:
            float: kg P2O5 per kg N.
        """
        return self.loader_class.emissions_factors.get_ef_p_per_n_excreted()

    def get_allocation_live_weight_energy(self):
        """
        Retrieves the energy in live weight sold, for milk / meat allocation.

        Returns:
            float: MJ per kg live weight.
        """
        return self.loader_class.emissions_factors.get_ef_allocation_live_weight_energy()

    def get_allocation_milk_energy(self):
        """
        Retrieves the energy in milk sold, for milk / meat allocation.

        Returns:
            float: MJ per kg milk.
        """
        return self.loader_class.emissions_factors.get_ef_allocation_milk_energy()

    def get_concentrate_dry_matter(self, con_type):
        """
        Retrieves the dry matter content of a concentrate type, % as fed (database column
        ``con_dry_matter_digestibility``, which holds dry matter content despite its name).

        Args:
            con_type (str): The type of concentrate.

        Returns:
            float: The dry matter content, % as fed.
        """
        return self.loader_class.concentrates.get_con_dry_matter_digestibility(con_type)

    def get_concentrate_digestibility(self, con_type):
        """
        Former name of :meth:`get_concentrate_dry_matter`, kept: it returns the dry matter content (% as fed), not a
        digestibility. For the digestibility use :meth:`get_concentrate_digestible_energy`.
        """
        return self.get_concentrate_dry_matter(con_type)
    

    def get_con_dry_matter_gross_energy(self, con_type):
        """
        Retrieves the gross energy of a concentrate type.

        Args:
            con_type (str): The type of concentrate.

        Returns:   
            float: The gross energy of the specified concentrate type in MJ/kg dry matter.
        """
        return self.loader_class.concentrates.get_gross_energy_mje_dry_matter(con_type)
    

    def get_forage_digestibility(self, forage):
        """
        Retrieves the dry matter digestibile energy proportion of gross energy of a forage type.

        Args:
            forage (str): The type of forage.

        Returns:
            float: The dry matter digestibile energy proportion of gross energy of the specified forage type.
        """
        return self.loader_class.grass.get_forage_dry_matter_digestibility(forage)
    

    def get_grass_dry_matter_gross_energy(self, forage):
        """
        Retrieves the gross energy of a forage type.

        Args:
            forage (str): The type of forage.

        Returns:
            float: The gross energy of the specified forage type in MJ/kg dry matter.
        """
        return self.loader_class.grass.get_gross_energy_mje_dry_matter(forage)
    

    def get_grass_crude_protein(self, forage):
        """
        Retrieves the crude protein content of a forage type as it is grazed. irish_grass is Teagasc's grazed grass
        (table feed_nutrition); every other type has its own value in grass_database.

        Args:
            forage (str): The type of forage.

        Returns:
            float: The crude protein content of the specified forage type, % of dry matter.
        """
        grazed = self.loader_class.feed_nutrition.get_grazed_crude_protein(forage)
        return self.loader_class.grass.get_crude_protein(forage) if grazed is None else grazed


    def get_indoor_forage_crude_protein(self, forage, silage=None):
        """
        Retrieves the crude protein content of the forage eaten indoors: the silage named; otherwise the default silage
        for irish_grass, and the forage's own protein for every other type.

        Args:
            forage (str): The type of forage.
            silage (str): The silage eaten indoors (optional).

        Returns:
            float: The crude protein content of the forage eaten indoors, % of dry matter.

        Raises:
            KeyError: if the silage named is not in the table feed_nutrition.
        """
        feeds = self.loader_class.feed_nutrition
        if silage is None:
            if feeds.get_grazed_crude_protein(forage) is None:
                return self.get_grass_crude_protein(forage)
            silage = feeds.get_default_silage()
        return feeds.get_silage_crude_protein(silage)


    def get_concentrate_crude_protein(self, con_type):
        """
        Retrieves the crude protein content of a concentrate type.

        Args:
            con_type (str): The type of concentrate.

        Returns:
            float: The crude protein content of the specified concentrate type.
        """
        return self.loader_class.concentrates.get_con_crude_protein(con_type)


    def get_concentrate_crude_protein_by_cohort(self, cohort):
        """
        Retrieves the crude protein of the concentrate a cattle cohort eats when its input con_type is 'concentrate':
        dairy concentrate for dairy cows and dairy-bred heifers, beef concentrate for every other cohort (table
        concentrate_by_cohort).

        Args:
            cohort (str): The cohort.

        Returns:
            float: The crude protein, % of dry matter, or None when the table has no row for the cohort.
        """
        return self.loader_class.concentrate_by_cohort.get_crude_protein(cohort)
    

    def get_concentrate_digestible_energy(self, con_type):
        """
        Retrieves the digestible share of the gross energy of a concentrate type (%).

        Args:
            con_type (str): The type of concentrate.

        Returns:
            float: The digestible energy, % of gross energy.
        """
        return self.loader_class.concentrates.get_con_digestible_energy(con_type)

    def get_concentrate_digestable_energy(self, con_type):
        """Deprecated misspelling of :meth:`get_concentrate_digestible_energy`, kept for one release."""
        warnings.warn("get_concentrate_digestable_energy is deprecated since cattle_lca 0.4.0; use "
                      "get_concentrate_digestible_energy", DeprecationWarning, stacklevel=2)
        return self.get_concentrate_digestible_energy(con_type)
    
    def _store(self, storage_type):
        """
        Returns the current name of a manure store; an old name gives a DeprecationWarning.
        """
        return self.loader_class.manure_store_names.get_current_name(storage_type)

    def get_housing_NH3(self, storage_type, cohort):
        """
        Retrieves the ammonia factor of the house, for the manure store it goes with (a slurry house or a house on
        straw). Ireland Informative Inventory Report 2026, section 5.2.1.

        Args:
            storage_type (str): The type of storage (e.g., 'tank_liquid_covered', 'cattle_nid_default').
            cohort (str): The cohort name.

        Returns:
            float: kg NH3-N per kg ammoniacal N excreted in the house.
        """
        return self.loader_class.manure_storage_nh3_factors.get_housing_factor(self._store(storage_type), cohort)

    def get_storage_NH3(self, storage_type, cohort):
        """
        Retrieves the ammonia factor of a manure store. Ireland Informative Inventory Report 2026, section 5.2.1.

        Args:
            storage_type (str): The type of storage (e.g., 'tank_liquid_covered', 'cattle_nid_default').
            cohort (str): The cohort name.

        Returns:
            float: kg NH3-N per kg ammoniacal N entering the store.
        """
        return self.loader_class.manure_storage_nh3_factors.get_storage_factor(self._store(storage_type), cohort)

    def get_storage_MCF(self, storage_type):
        """
        Retrieves the emissions factor for MCF storage.

        Args:
            storage_type (str): The type of storage (e.g., 'tank_liquid_covered', 'solid').

        Returns:
            callable: Getter of the emissions factor for the specified type of MCF storage.
        """
        store = self._store(storage_type)
        if store not in self.storage_MCF:
            raise KeyError(f"unknown mm_storage '{storage_type}'; stores that can be used: {', '.join(self.storage_MCF)}")
        return self.storage_MCF[store]

    def get_storage_N2O(self, storage_type, cohort):
        """
        Retrieves the direct N2O factor of a manure store (IPCC 2019 Table 10.21), which applies to the N excreted
        into it. The store 'cattle_nid_default' has its own factor for each cohort.

        Args:
            storage_type (str): The type of storage (e.g., 'tank_liquid_covered', 'cattle_nid_default').
            cohort (str): The cohort name.

        Returns:
            float: kg N2O-N per kg N excreted into the store.
        """
        return self.loader_class.manure_storage_n2o_factors.get_factor(self._store(storage_type), cohort)

    def get_daily_spreading(self, spreading_type, cohort):
        """
        Retrieves the ammonia factor of a spreading method. Ireland Informative Inventory Report 2026, section 5.2.1.
        The method 'cattle_nid_default' has its own factor for each cohort.

        Args:
            spreading_type (str): The type of spreading (e.g., 'broadcast', 'trailing shoe', 'cattle_nid_default').
            cohort (str): The cohort name.

        Returns:
            float: kg NH3-N per kg ammoniacal N spread.
        """
        return self.loader_class.manure_spreading_nh3_factors.get_factor(spreading_type, cohort)
    

    def get_ef_urea(self):
        """
        Retrieves the emissions factor for urea.

        Returns:
            float: The emissions factor for urea.
        """
        return self.loader_class.emissions_factors.get_ef_urea()
    

    def get_ef_urea_abated(self):
        """
        Retrieves the emissions factor for abated urea.

        Returns:
            float: The emissions factor for abated urea.
        """
        return self.loader_class.emissions_factors.get_ef_urea_and_nbpt()
    

    @staticmethod
    def _nh3_n_per_kg_n(g_nh3_per_kg_n):
        """kg NH3-N per kg N from a factor printed as g NH3 per kg N (IIR 2026 Annex E Table E.8)."""
        return g_nh3_per_kg_n / units.G_PER_KG / units.NH3_N_TO_NH3

    def get_ef_fracGASF_urea(self):
        """
        Retrieves FracGASF for urea (IPCC 2019 Eq. 11.9), the share of urea N lost as NH3: kg NH3-N per kg N
        applied (IIR 2026 Annex E Table E.8, 195 g NH3 per kg N, converted on read). NH3 only; NOx is not counted
        (NID 2026 p. 185).

        Before 0.4.0: ``get_ef_urea_to_nh3_and_nox`` (0.45, the UK model's maximum).

        Returns:
            float: kg NH3-N (kg N)-1.
        """
        return self._nh3_n_per_kg_n(self.loader_class.emissions_factors.get_ef_nh3_urea())

    def get_ef_fracGASF_urea_abated(self):
        """
        Retrieves FracGASF for protected (stabilised) urea (IPCC 2019 Eq. 11.9), the share of its N lost as NH3:
        kg NH3-N per kg N applied (IIR 2026 Annex E Table E.8, 41.925 g NH3 per kg N, converted on read). NH3 only.

        Before 0.4.0: ``get_ef_urea_abated_to_nh3_and_nox`` (0.09675).

        Returns:
            float: kg NH3-N (kg N)-1.
        """
        return self._nh3_n_per_kg_n(self.loader_class.emissions_factors.get_ef_nh3_urea_and_nbpt())

    def get_ef_urea_to_nh3_and_nox(self):
        """Deprecated name (0.4.0) of :meth:`get_ef_fracGASF_urea`, kept for one release. NOx is not counted."""
        warnings.warn("get_ef_urea_to_nh3_and_nox is deprecated since cattle_lca 0.4.0; use get_ef_fracGASF_urea "
                      "(NH3 only)", DeprecationWarning, stacklevel=2)
        return self.get_ef_fracGASF_urea()

    def get_ef_urea_abated_to_nh3_and_nox(self):
        """Deprecated name (0.4.0) of :meth:`get_ef_fracGASF_urea_abated`, kept for one release. NOx is not counted."""
        warnings.warn("get_ef_urea_abated_to_nh3_and_nox is deprecated since cattle_lca 0.4.0; use "
                      "get_ef_fracGASF_urea_abated (NH3 only)", DeprecationWarning, stacklevel=2)
        return self.get_ef_fracGASF_urea_abated()


    def get_ef_fraction_leach_runoff(self):
        """
        Retrieves the fraction of leaching and runoff.

        Returns:
            float: The fraction of leaching and runoff.

        """
        return self.loader_class.emissions_factors.get_ef_frac_leach_runoff()
    

    def get_indirect_atmospheric_deposition(self):
        """
        Retrieves the emissions factor for indirect N2O from atmospheric deposition to soils and water.

        Returns:
            float: The emissions factor for indirect N2O from atmospheric deposition to soils and water.
        """
        return self.loader_class.emissions_factors.get_ef_indirect_n2o_atmospheric_deposition_to_soils_and_water()

    def get_characterisation_factor_cml(self, category, flow, compartment):
        """
        Retrieves a CML characterisation factor (table characterisation_factors_cml), e.g.
        ("eutrophication", "ammonia", "air") -> kg PO4e per kg NH3.

        Returns:
            float: The factor.
        """
        return self.loader_class.characterisation_factors_cml.get_factor(category, flow, compartment)

    def get_characterisation_factor_ef31(self, category, flow, compartment):
        """
        Retrieves a JRC Environmental Footprint 3.1 characterisation factor (table characterisation_factors_ef31), e.g.
        ("eutrophication_marine", "ammonia", "air") -> kg N eq per kg NH3 (Irish value where EF 3.1 has one).

        Returns:
            float: The factor.
        """
        return self.loader_class.characterisation_factors_ef31.get_factor(category, flow, compartment)

    def get_eutrophication_nh3(self):
        """
        Retrieves the eutrophication weight of NH3 emitted to air (kg PO4e per kg NH3).

        Returns:
            float: The weight.
        """
        return self.get_characterisation_factor_cml("eutrophication", "ammonia", "air")

    def get_eutrophication_n_to_water(self):
        """
        Retrieves the eutrophication weight of N leached to water (kg PO4e per kg N).

        Returns:
            float: The weight.
        """
        return self.get_characterisation_factor_cml("eutrophication", "nitrogen", "water")

    def get_eutrophication_p_to_water(self):
        """
        Retrieves the eutrophication weight of P leached to water (kg PO4e per kg P).

        Returns:
            float: The weight.
        """
        return self.get_characterisation_factor_cml("eutrophication", "phosphorus", "water")
    

    def get_indirect_leaching(self):
        """
        Retrieves the emissions factor for indirect N2O from leaching and runoff.

        Returns:
            float: The emissions factor for indirect N2O from leaching and runoff.
        """
        return self.loader_class.emissions_factors.get_ef_indirect_n2o_from_leaching_and_runoff()


    def get_ef_urea_co2(self):
        """
        Retrieves the emissions factor for CO2 from urea.

        Returns:
            float: The emissions factor for CO2 from urea.
        """
        return float(self.loader_class.emissions_factors.get_ef_urea_co2())
    

    def get_ef_lime_co2(self):
        """
        Retrieves the emissions factor for CO2 from lime.

        Returns:
            float: The emissions factor for CO2 from lime.
        """
        return float(self.loader_class.emissions_factors.get_ef_lime_co2())
    

    def get_p_excreted_per_head(self, cohort, milk_kg_per_year=None):
        """
        Retrieves the phosphorus excreted per head per year (kg P), from the Nitrates Regulations, Schedule 2 Table 6
        (S.I. 42/2025; table p_excretion_by_cohort). Dairy cows by band of milk yield.

        Args:
            cohort (str): The cohort.
            milk_kg_per_year (float): Milk yield, kg a year (dairy cows).

        Returns:
            float: kg P per head per year.
        """
        return self.loader_class.p_excretion_by_cohort.get_p_excreted(cohort, milk_kg_per_year)

    def get_frac_p_leach(self):
        """
        Retrieves the fraction of P leaching.

        Returns:
            float: The fraction of P leaching.
        """
        return float(self.loader_class.emissions_factors.get_ef_Frac_P_Leach())
    

    def get_ef_AN_fertiliser(self):
        """
        Retrieves the emissions factor for ammonium nitrate fertiliser.

        Returns:
            float: The emissions factor for ammonium nitrate fertiliser.
        """
        return self.loader_class.emissions_factors.get_ef_ammonium_nitrate()
    

    def get_ef_fracGASF_AN_fertiliser(self):
        """
        Retrieves FracGASF for CAN and other non-urea fertiliser (IPCC 2019 Eq. 11.9), the share of their N lost as
        NH3: kg NH3-N per kg N applied (IIR 2026 Annex E Table E.8, 24 g NH3 per kg N, converted on read). NH3 only.

        Before 0.4.0: ``get_ef_AN_fertiliser_to_nh3_and_nox`` (0.02).

        Returns:
            float: kg NH3-N (kg N)-1.
        """
        return self._nh3_n_per_kg_n(self.loader_class.emissions_factors.get_ef_nh3_ammonium_fertilisers())

    def get_ef_AN_fertiliser_to_nh3_and_nox(self):
        """Deprecated name (0.4.0) of :meth:`get_ef_fracGASF_AN_fertiliser`, kept for one release. NOx is not counted."""
        warnings.warn("get_ef_AN_fertiliser_to_nh3_and_nox is deprecated since cattle_lca 0.4.0; use "
                      "get_ef_fracGASF_AN_fertiliser (NH3 only)", DeprecationWarning, stacklevel=2)
        return self.get_ef_fracGASF_AN_fertiliser()
    

    def get_upstream_diesel_co2e_indirect(self):
        """
        Retrieves the upstream emissions co2e factor for diesel (indirect).

        Returns:
            float: The upstream emissions co2e factor for diesel (indirect).
        """
        return self.loader_class.upstream.get_upstream_kg_co2e(
            "diesel_indirect"
        )
    

    def get_upstream_diesel_co2e_direct(self):
        """
        Retrieves the upstream emissions co2e factor for diesel (direct).

        Returns:
            float: The upstream emissions co2e factor for diesel (direct).
        """
        return self.loader_class.upstream.get_upstream_kg_co2e("diesel_direct")
    

    def get_upstream_diesel_po4e_indirect(self):
        """
        Retrieves the upstream emissions po4e factor for diesel (indirect).

        Returns:
            float: The upstream emissions po4e factor for diesel (indirect).
        """
        return self.loader_class.upstream.get_upstream_kg_po4e(
            "diesel_indirect"
        )
    

    def get_upstream_diesel_po4e_direct(self):
        """
        Retrieves the upstream emissions po4e factor for diesel (direct).

        Returns:
            float: The upstream emissions po4e factor for diesel (direct).
        """
        return self.loader_class.upstream.get_upstream_kg_po4e("diesel_direct")
    

    def get_upstream_electricity_co2e(self):
        """
        Retrieves the upstream emissions co2e factor for electricity.

        Returns:
            float: The upstream emissions co2e factor for electricity.
        """
        return self.loader_class.upstream.get_upstream_kg_co2e("electricity_consumed"
        )  # European (RER) market average, ecoinvent 3.9
    

    def get_upstream_electricity_po4e(self):
        """
        Retrieves the upstream emissions po4e factor for electricity.

        Returns:
            float: The upstream emissions po4e factor for electricity.
        """
        return self.loader_class.upstream.get_upstream_kg_po4e("electricity_consumed")  # European (RER) market average, ecoinvent 3.9
    

    def get_upstream_AN_fertiliser_co2e(self):
        """
        Retrieves the upstream emissions co2e factor for ammonium nitrate fertiliser.

        Returns:
            float: The upstream emissions co2e factor for ammonium nitrate fertiliser.
        """
        return self.loader_class.upstream.get_upstream_kg_co2e("ammonium_nitrate_fertiliser")
    

    def get_upstream_urea_fertiliser_co2e(self):
        """
        Retrieves the upstream emissions co2e factor for urea fertiliser.

        Returns:
            float: The upstream emissions co2e factor for urea fertiliser.
        """
        return self.loader_class.upstream.get_upstream_kg_co2e("urea_fert")
    
    
    def get_upstream_triple_phosphate_co2e(self):
        """
        Retrieves the upstream emissions co2e factor for triple superphosphate.

        Returns:
            float: The upstream emissions co2e factor for triple superphosphate.
        """
        return self.loader_class.upstream.get_upstream_kg_co2e("triple_superphosphate")
    

    def get_upstream_potassium_chloride_co2e(self):
        """
        Retrieves the upstream emissions co2e factor for potassium chloride.

        Returns:
            float: The upstream emissions co2e factor for potassium chloride.
        """
        return self.loader_class.upstream.get_upstream_kg_co2e("potassium_chloride")
    

    def get_upstream_lime_co2e(self):
        """
        Retrieves the upstream emissions co2e factor for lime.

        Returns:
            float: The upstream emissions co2e factor for lime.
        """
        return self.loader_class.upstream.get_upstream_kg_co2e("lime")
    

    def get_upstream_AN_fertiliser_po4e(self):
        """
        Retrieves the upstream emissions po4e factor for ammonium nitrate fertiliser.

        Returns:
            float: The upstream emissions po4e factor for ammonium nitrate fertiliser.
        """
        return  self.loader_class.upstream.get_upstream_kg_po4e(
            "ammonium_nitrate_fertiliser"
        )  
    

    def get_upstream_urea_fertiliser_po4e(self):
        """
        Retrieves the upstream emissions po4e factor for urea fertiliser.

        Returns:
            float: The upstream emissions po4e factor for urea fertiliser.
        """
        return  self.loader_class.upstream.get_upstream_kg_po4e(
            "urea_fert"
        )
    
    def get_upstream_triple_phosphate_po4e(self):
        """
        Retrieves the upstream emissions po4e factor for triple superphosphate.

        Returns:
            float: The upstream emissions po4e factor for triple superphosphate.
        """
        return  self.loader_class.upstream.get_upstream_kg_po4e(
            "triple_superphosphate"
        )
    
    def get_upstream_potassium_chloride_po4e(self):
        """
        Retrieves the upstream emissions po4e factor for potassium chloride.

        Returns:
            float: The upstream emissions po4e factor for potassium chloride.
        """
        return  self.loader_class.upstream.get_upstream_kg_po4e(
            "potassium_chloride"
        )
    
    def get_upstream_lime_po4e(self):
        """
        Retrieves the upstream emissions po4e factor for lime.

        Returns:
            float: The upstream emissions po4e factor for lime.
        """
        return  self.loader_class.upstream.get_upstream_kg_po4e(
            "lime"
        )

    def get_upstream_concentrate_co2e(self, con_type):
        """
        Retrieves the upstream emissions co2e factor for concentrate.

        Returns:
            float: The upstream emissions co2e factor for concentrate.
        """
        return self.loader_class.concentrates.get_con_co2_e(con_type)
    
    def get_upstream_concentrate_po4e(self, con_type):
        """
        Retrieves the upstream emissions po4e factor for concentrate.

        Returns:
            float: The upstream emissions po4e factor for concentrate.
        """
        return self.loader_class.concentrates.get_con_po4_e(con_type)
    







"""
Models Module
-------------

This module contains classes for representing and manipulating dynamic data structures used in livestock data management, specifically for lifecycle assessment in cattle farming. It includes classes for handling animal data, emissions factors, grass data, concentrate data, and upstream data.

Classes:
    DynamicData: A base class for creating objects that hold dynamic data.
    AnimalCategory: Represents different categories of animals on a farm, inheriting from DynamicData.
    AnimalCollection: Represents a collection of animal categories, inheriting from DynamicData.
    Farm: Represents a farm entity, inheriting from DynamicData.
    Animal_Features: Contains all features related to animals used in lifecycle assessment.
    Emissions_Factors: Holds emissions factors data relevant to lifecycle assessment.
    Grass: Contains data about different types of grasses.
    Concentrate: Contains data about different types of animal feed concentrates.
    Upstream: Contains upstream data such as resources used and emissions released before reaching the farm.

Functions:
    load_grass_data(): Loads and returns grass data.
    load_concentrate_data(): Loads and returns concentrate data.
    load_upstream_data(): Loads and returns upstream data.
    load_emissions_factors_data(): Loads and returns emissions factors data.
    load_animal_features_data(): Loads and returns animal features data.
    load_farm_data(farm_data_frame): Takes a DataFrame and returns a dictionary of Farm objects.
    load_livestock_data(animal_data_frame): Takes a DataFrame and returns a dictionary of AnimalCollection objects mapped by farm ID.
    print_livestock_data(data): Utility function to print livestock data for debugging or logging.

The classes mainly serve as containers for the data loaded from external sources like databases or CSV files, enabling structured access and manipulation of this data within the lifecycle assessment processes.
"""
import pandas
import copy
import warnings

from cattle_lca.resource_manager import units

# The cattle cohorts of the model. Sheep can be in the same input; they are for sheep_lca.
CATTLE_COHORTS = ("dairy_cows", "suckler_cows", "bulls") + tuple(
    f"{breed}_{group}" for breed in ("DxD", "DxB", "BxB")
    for group in ("calves_m", "calves_f", "heifers_less_2_yr", "heifers_more_2_yr", "steers_less_2_yr", "steers_more_2_yr"))


class DynamicData(object):
    """
    A base class for creating dynamic data objects. This class is designed to create instances with attributes
    that are dynamically assigned based on input data. It allows for the easy creation and manipulation of
    data objects without needing a predefined class structure.

    Attributes are set based on two inputs: a defaults dictionary and a data dictionary. The defaults dictionary
    provides initial values for attributes, ensuring that the object has all necessary attributes with default values.
    The data dictionary contains actual values meant to override these defaults where applicable.

    Parameters:
        data (dict): A dictionary containing actual values for attributes of the instance. Keys correspond to attribute
                     names, and values correspond to the values those attributes should take.
        defaults (dict, optional): A dictionary containing default values for attributes of the instance. Keys
                                   correspond to attribute names, and values are the default values those attributes
                                   should take. Defaults to an empty dictionary if not provided.

    """
    def __init__(self, data, defaults={}):
        # Set the defaults first
        for variable, value in defaults.items():
            setattr(self, variable, value)

        # Overwrite the defaults with the real values
        for variable, value in data.items():
            setattr(self, variable, value)


class AnimalCategory(DynamicData):
    """
    A specialized data container class for animal categories, extending DynamicData. This class is designed
    to store and manage information specific to different types of animals.
    It predefines a set of attributes with default values relevant to animal data management.

    Inherits from:
        DynamicData: Inherits the capability to dynamically set attributes based on input data.

    Default Attributes (and their default values):
        pop (int): Population count of the animals in this category (default: 0).
        daily_milk (float): Average daily milk production per animal, in litres (default: 0.0).
        milk_fat (float, optional): Milk fat content, % of milk. It sets the energy needed for milk, so the feed eaten.
            Not set by default: when missing or blank, the database default is used (dairy or suckler cows).
        milk_protein (float, optional): Milk protein content, % of milk. It sets the N that leaves in the milk.
            Not set by default: when missing or blank, the database default is used (dairy or suckler cows).
        weight (float): Average weight per animal, in kilograms (default: 0.0).
        forage (str): Type of forage consumed by the animals (default: 'average').
        silage (str, optional): Silage eaten indoors, for its protein only: 'average_grass_silage', 'good_grass_silage',
            'maize_silage', 'red_clover_silage' or 'whole_crop_wheat_silage'. Not set by default: when missing or blank,
            'irish_grass' takes average grass silage indoors, and any other forage keeps its own protein all year.
        grazing (str): Type of grazing condition (default: 'pasture').
        con_type (str): Type of concentrate feed provided (default: 'concentrate'). For 'concentrate', the protein is
            that of the cohort's concentrate, dairy or beef (table concentrate_by_cohort).
        con_amount (float): Amount of concentrate feed provided per day, in kilograms (default: 0.0).
        t_outdoors (int): Average time spent outdoors per day, in hours (default: 24).
        t_indoors (int): Average time spent indoors per day, in hours (default: 0).
        t_stabled (int): Average time spent in stable conditions per day, in hours (default: 0).
        mm_storage (str): Type of manure management storage system. When missing or blank: 'cattle_nid_default' for
            cattle, 'solid' for sheep. One of 'tank_liquid_covered'
            (slurry tank with a crust or cover), 'tank_liquid_uncovered', 'pit storage', 'deep bedding', 'solid', 'biodigester'
            or 'cattle_nid_default' (the national inventory's mix of pit and deep bedding). The old names 'tank liquid'
            (now 'tank_liquid_covered') and 'tank solid' (now 'tank_liquid_uncovered') still work in 0.4.0.
        daily_spreading (str): Type of manure spreading technique used daily. When missing or blank: 'cattle_nid_default'
            for cattle, 'none' for sheep. One of 'broadcast'
            (splashplate), 'trailing hose', 'trailing shoe', 'injection', 'manure' (solid manure), 'none' or
            'cattle_nid_default' (the national inventory's mix of methods, with solid manure from deep bedding).
        n_sold (int): Number of animals sold from this category (default: 0).
        n_bought (int): Number of animals bought into this category (default: 0).

    Parameters:
        data (dict): A dictionary containing actual values for attributes of the animal category. Keys correspond
                     to attribute names, and values correspond to the values those attributes should take.

    """
    def __init__(self, data):
        cattle = data.get("cohort") in CATTLE_COHORTS
        defaults = {
            "pop": 0,
            "daily_milk": 0,
            "weight": 0,
            "forage": "average",
            "grazing": "pasture",
            "con_type": "concentrate",
            "con_amount": 0,
            "t_outdoors": 24,
            "t_indoors": 0,
            "t_stabled": 0,
            "mm_storage": "cattle_nid_default" if cattle else "solid",
            "daily_spreading": "cattle_nid_default" if cattle else "none",
            "n_sold": 0,
            "n_bought": 0,
        }

        # a blank store or spreading method is the same as a missing one
        data = {k: v for k, v in data.items()
                if k not in ("mm_storage", "daily_spreading") or not (pandas.isna(v) or v == "")}

        super(AnimalCategory, self).__init__(data, defaults)


class AnimalCollection(DynamicData):#
    """
    A data container class for a collection of animal categories. It extends the
    DynamicData class to enable dynamic attribute assignment based on input data, typically used to represent a group
    of animals categorized by species, age, or other criteria.

    Inherits from:
        DynamicData: Inherits the capability to dynamically set attributes based on input data.

    Parameters:
        data (dict): A dictionary where keys represent category names or identifiers, and values are instances of
                     AnimalCategory or similar data structures that hold information specific to each animal group.

    """
    def __init__(self, data):
        super(AnimalCollection, self).__init__(data)


class Farm(DynamicData):
    """
    A data container class representing a "farm", or similar unit, extending the DynamicData class to enable dynamic attribute assignment
    based on input data. This class is typically used to encapsulate all relevant information about a "farm", including
    details about various animal collections, resources, and management practices.

    Inherits from:
        DynamicData: Inherits the capability to dynamically set attributes based on input data.

    Parameters:
        data (dict): A dictionary containing attributes and values that represent various aspects of the farm. This
                     can include information such as the farm's ID, location, size, and any specific animal collections
                     associated with the farm.
    """
    def __init__(self, data):  # , animal_collections):
        # self.animals = animal_collections.get(data.get("farm_id"))

        super(Farm, self).__init__(data)


######################################################################################
# Animal Features Data
######################################################################################
class Animal_Features(object):
    """
    A class that encapsulates various features and statistical data related to different categories of farm animals.
    This class is designed to store and provide access to a wide array of information concerning animal characteristics,
    such as weight gain, mature weight, milk protein for different animal categories like dairy cows,
    suckler cows, bulls, and various calf types.

    Attributes:
        data_frame (pandas.DataFrame): A DataFrame containing animal features data.
        animal_features (dict): A dictionary storing all the animal features with keys representing the feature names
                                and values representing the corresponding data extracted from the DataFrame.

    Parameters:
        data (pandas.DataFrame): The DataFrame containing the animal features data. Expected to contain columns such as
                                 'birth_weight', 'mature_weight_bulls', 'dairy_cows_weight_gain', etc., with each row
                                 representing a different set of animal feature values.

    Methods:
        Various getter methods for each animal feature, such as get_birth_weight(), get_mature_weight_bulls(), etc.,
        which return the respective values from the animal_features dictionary.

    Usage:
        # Assuming animal_features_df is a pandas DataFrame containing the relevant animal features data
        animal_features = Animal_Features(animal_features_df)
        mature_weight = animal_features.get_mature_weight_dairy_cows()
    """
    def __init__(self, data):
        self.data_frame = data

        self.animal_features = {}

        for _, row in self.data_frame.iterrows():
            birth_weight = row.get("birth_weight")
            mature_weight_bulls = row.get("mature_weight_bulls")
            mature_weight_dairy_cows = row.get("mature_weight_dairy_cows")
            mature_weight_suckler_cows = row.get("mature_weight_suckler_cows")
            dairy_cows_weight_gain = row.get("dairy_cows_weight_gain")
            suckler_cows_weight_gain = row.get("suckler_cows_weight_gain")
            DxD_calves_f_weight_gain = row.get("DxD_calves_f_weight_gain")
            DxD_calves_m_weight_gain = row.get("DxD_calves_m_weight_gain")
            DxB_calves_f_weight_gain = row.get("DxB_calves_f_weight_gain")
            DxB_calves_m_weight_gain = row.get("DxB_calves_m_weight_gain")
            BxB_calves_m_weight_gain = row.get("BxB_calves_m_weight_gain")
            BxB_calves_f_weight_gain = row.get("BxB_calves_f_weight_gain")
            DxD_heifers_less_2_yr_weight_gain = row.get(
                "DxD_heifers_less_2_yr_weight_gain"
            )
            DxD_steers_less_2_yr_weight_gain = row.get(
                "DxD_steers_less_2_yr_weight_gain"
            )
            DxB_heifers_less_2_yr_weight_gain = row.get(
                "DxB_heifers_less_2_yr_weight_gain"
            )
            DxB_steers_less_2_yr_weight_gain = row.get(
                "DxB_steers_less_2_yr_weight_gain"
            )
            BxB_heifers_less_2_yr_weight_gain = row.get(
                "BxB_heifers_less_2_yr_weight_gain"
            )
            BxB_steers_less_2_yr_weight_gain = row.get(
                "BxB_steers_less_2_yr_weight_gain"
            )
            DxD_heifers_more_2_yr_weight_gain = row.get(
                "DxD_heifers_more_2_yr_weight_gain"
            )
            DxD_steers_more_2_yr_weight_gain = row.get(
                "DxD_steers_more_2_yr_weight_gain"
            )
            DxB_heifers_more_2_yr_weight_gain = row.get(
                "DxB_heifers_more_2_yr_weight_gain"
            )
            DxB_steers_more_2_yr_weight_gain = row.get(
                "DxB_steers_more_2_yr_weight_gain"
            )
            BxB_heifers_more_2_yr_weight_gain = row.get(
                "BxB_heifers_more_2_yr_weight_gain"
            )
            BxB_steers_more_2_yr_weight_gain = row.get(
                "BxB_steers_more_2_yr_weight_gain"
            )
            bulls_weight_gain = row.get("bulls_weight_gain")
            milk_protein_percent_dairy_cows = row.get("milk_protein_percent_dairy_cows")
            milk_protein_percent_suckler_cows = row.get("milk_protein_percent_suckler_cows")
            milk_fat_percent_dairy_cows = row.get("milk_fat_percent_dairy_cows")
            milk_fat_percent_suckler_cows = row.get("milk_fat_percent_suckler_cows")

            self.animal_features = {
                "birth_weight": birth_weight,
                "mature_weight_bulls": mature_weight_bulls,
                "mature_weight_dairy_cows": mature_weight_dairy_cows,
                "mature_weight_suckler_cows": mature_weight_suckler_cows,
                "dairy_cows_weight_gain": dairy_cows_weight_gain,
                "suckler_cows_weight_gain": suckler_cows_weight_gain,
                "DxD_calves_f_weight_gain": DxD_calves_f_weight_gain,
                "DxD_calves_m_weight_gain": DxD_calves_m_weight_gain,
                "DxB_calves_f_weight_gain": DxB_calves_f_weight_gain,
                "DxB_calves_m_weight_gain": DxB_calves_m_weight_gain,
                "BxB_calves_m_weight_gain": BxB_calves_m_weight_gain,
                "BxB_calves_f_weight_gain": BxB_calves_f_weight_gain,
                "DxD_heifers_less_2_yr_weight_gain": DxD_heifers_less_2_yr_weight_gain,
                "DxD_steers_less_2_yr_weight_gain": DxD_steers_less_2_yr_weight_gain,
                "DxB_heifers_less_2_yr_weight_gain": DxB_heifers_less_2_yr_weight_gain,
                "DxB_steers_less_2_yr_weight_gain": DxB_steers_less_2_yr_weight_gain,
                "BxB_heifers_less_2_yr_weight_gain": BxB_heifers_less_2_yr_weight_gain,
                "BxB_steers_less_2_yr_weight_gain": BxB_steers_less_2_yr_weight_gain,
                "DxD_heifers_more_2_yr_weight_gain": DxD_heifers_more_2_yr_weight_gain,
                "DxD_steers_more_2_yr_weight_gain": DxD_steers_more_2_yr_weight_gain,
                "DxB_heifers_more_2_yr_weight_gain": DxB_heifers_more_2_yr_weight_gain,
                "DxB_steers_more_2_yr_weight_gain": DxB_steers_more_2_yr_weight_gain,
                "BxB_heifers_more_2_yr_weight_gain": BxB_heifers_more_2_yr_weight_gain,
                "BxB_steers_more_2_yr_weight_gain": BxB_steers_more_2_yr_weight_gain,
                "bulls_weight_gain": bulls_weight_gain,
                "milk_protein_percent_dairy_cows": milk_protein_percent_dairy_cows,
                "milk_protein_percent_suckler_cows": milk_protein_percent_suckler_cows,
                "milk_fat_percent_dairy_cows": milk_fat_percent_dairy_cows,
                "milk_fat_percent_suckler_cows": milk_fat_percent_suckler_cows,
            }

    def get_birth_weight(self):
        """
        Get the birth weight of the animals.

        Returns:
            float: The birth weight of the animals.
        """
        return self.animal_features.get("birth_weight")

    def get_mature_weight_bulls(self):
        """
        Get the mature weight of bulls.

        Returns:
            float: The mature weight of bulls.
        """
        return self.animal_features.get("mature_weight_bulls")

    def get_mature_weight_dairy_cows(self):
        """
        Get the mature weight of dairy cows.

        Returns:
            float: The mature weight of dairy cows.
        """
        return self.animal_features.get("mature_weight_dairy_cows")

    def get_mature_weight_suckler_cows(self):
        """
        Get the mature weight of suckler cows.

        Returns:
            float: The mature weight of suckler cows.
        """
        return self.animal_features.get("mature_weight_suckler_cows")

    def get_dairy_cows_weight_gain(self):
        """
        Get the weight gain of dairy cows.

        Returns:
            float: The weight gain of dairy cows.
        """
        return self.animal_features.get("dairy_cows_weight_gain")

    def get_suckler_cows_weight_gain(self):
        """
        Get the weight gain of suckler cows.

        Returns:
            float: The weight gain of suckler cows.
        """
        return self.animal_features.get("suckler_cows_weight_gain")

    def get_DxD_calves_m_weight_gain(self):
        """
        Get the weight gain of DxD male calves.

        Returns:
            float: The weight gain of dairy male calves.
        """
        return self.animal_features.get("DxD_calves_m_weight_gain")

    def get_DxD_calves_f_weight_gain(self):
        """
        Get the weight gain of DxD female calves.

        Returns:
            float: The weight gain of dairy female calves.
        """
        return self.animal_features.get("DxD_calves_f_weight_gain")

    def get_DxB_calves_m_weight_gain(self):
        """
        Get the weight gain of DxB male calves.

        Returns:
            float: The weight gain of dairy-beef male calves.
        """
        return self.animal_features.get("DxB_calves_m_weight_gain")

    def get_DxB_calves_f_weight_gain(self):
        """
        Get the weight gain of DxB female calves.

        Returns:
            float: The weight gain of dairy-beef female calves.
        """
        return self.animal_features.get("DxB_calves_f_weight_gain")

    def get_BxB_calves_m_weight_gain(self):
        """
        Get the weight gain of BxB male calves.

        Returns:
            float: The weight gain of suckler beef male calves.
        """
        return self.animal_features.get("BxB_calves_m_weight_gain")

    def get_BxB_calves_f_weight_gain(self):
        """
        Get the weight gain of BxB female calves.

        Returns:
            float: The weight gain of suckler beef female calves.
        """
        return self.animal_features.get("BxB_calves_f_weight_gain")

    def get_DxD_heifers_less_2_yr_weight_gain(self):
        """
        Get the weight gain of DxD heifers less than 2 years old.

        Returns:
            float: The weight gain of dairy heifers less than 2 years old.
        """
        return self.animal_features.get("DxD_heifers_less_2_yr_weight_gain")

    def get_DxD_steers_less_2_yr_weight_gain(self):
        """
        Get the weight gain of DxD steers less than 2 years old.

        Returns:
            float: The weight gain of dairy steers less than 2 years old.
        """
        return self.animal_features.get("DxD_steers_less_2_yr_weight_gain")

    def get_DxB_heifers_less_2_yr_weight_gain(self):
        """
        Get the weight gain of DxB heifers less than 2 years old.

        Returns:
            float: The weight gain of dairy-beef heifers less than 2 years old.
        """
        return self.animal_features.get("DxB_heifers_less_2_yr_weight_gain")

    def get_DxB_steers_less_2_yr_weight_gain(self):
        """
        Get the weight gain of DxB steers less than 2 years old.

        Returns:
            float: The weight gain of dairy-beef steers less than 2 years old.
        """
        return self.animal_features.get("DxB_steers_less_2_yr_weight_gain")

    def get_BxB_heifers_less_2_yr_weight_gain(self):
        """
        Get the weight gain of BxB heifers less than 2 years old.

        Returns:
            float: The weight gain of suckler beef heifers less than 2 years old.
        """
        return self.animal_features.get("BxB_heifers_less_2_yr_weight_gain")

    def get_BxB_steers_less_2_yr_weight_gain(self):
        """
        Get the weight gain of BxB steers less than 2 years old.

        Returns:
            float: The weight gain of suckler beef steers less than 2 years old.
        """
        return self.animal_features.get("BxB_steers_less_2_yr_weight_gain")

    def get_DxD_heifers_more_2_yr_weight_gain(self):
        """
        Get the weight gain of DxD heifers more than 2 years old.

        Returns:
            float: The weight gain of dairy heifers more than 2 years old.
        """
        return self.animal_features.get("DxD_heifers_more_2_yr_weight_gain")

    def get_DxD_steers_more_2_yr_weight_gain(self):
        """
        Get the weight gain of DxD steers more than 2 years old.

        Returns:
            float: The weight gain of dairy steers more than 2 years old.
        """
        return self.animal_features.get("DxD_steers_more_2_yr_weight_gain")

    def get_DxB_heifers_more_2_yr_weight_gain(self):
        """
        Get the weight gain of DxB heifers more than 2 years old.

        Returns:
            float: The weight gain of dairy-beef heifers more than 2 years old.
        """
        return self.animal_features.get("DxB_heifers_more_2_yr_weight_gain")

    def get_DxB_steers_more_2_yr_weight_gain(self):
        """
        Get the weight gain of DxB steers more than 2 years old.

        Returns:
            float: The weight gain of dairy-beef steers more than 2 years old.
        """
        return self.animal_features.get("DxB_steers_more_2_yr_weight_gain")

    def get_BxB_heifers_more_2_yr_weight_gain(self):
        """
        Get the weight gain of BxB heifers more than 2 years old.

        Returns:
            float: The weight gain of suckler beef heifers more than 2 years old.
        """
        return self.animal_features.get("BxB_heifers_more_2_yr_weight_gain")

    def get_BxB_steers_more_2_yr_weight_gain(self):
        """
        Get the weight gain of BxB steers more than 2 years old.

        Returns:
            float: The weight gain of suckler beef steers more than 2 years old.
        """
        return self.animal_features.get("BxB_steers_more_2_yr_weight_gain")

    def get_bulls_weight_gain(self):
        """
        Get the weight gain of bulls.

        Returns:
            float: The weight gain of bulls.
        """
        return self.animal_features.get("bulls_weight_gain")

    def get_milk_protein_percent_dairy_cows(self):
        """
        Get the default milk protein content of dairy cows, used when an animal has no milk_protein input.

        Returns:
            float: Milk protein content (% of milk).
        """
        return self.animal_features.get("milk_protein_percent_dairy_cows")

    def get_milk_protein_percent_suckler_cows(self):
        """
        Get the default milk protein content of suckler cows, used when an animal has no milk_protein input.

        Returns:
            float: Milk protein content (% of milk).
        """
        return self.animal_features.get("milk_protein_percent_suckler_cows")

    def get_milk_fat_percent_dairy_cows(self):
        """
        Get the default milk fat content of dairy cows, used when an animal has no milk_fat input.

        Returns:
            float: Milk fat content (% of milk).
        """
        return self.animal_features.get("milk_fat_percent_dairy_cows")

    def get_milk_fat_percent_suckler_cows(self):
        """
        Get the default milk fat content of suckler cows, used when an animal has no milk_fat input.

        Returns:
            float: Milk fat content (% of milk).
        """
        return self.animal_features.get("milk_fat_percent_suckler_cows")

    def get_data(self):
        """
        Get the DataFrame containing the animal features data.

        Returns:
            pandas.DataFrame: The DataFrame containing the animal features data.
        """
        return self.data_frame

    def is_loaded(self):
        """
        Check if the animal features data has been successfully loaded.

        Returns:
            bool: True if the data has been loaded, False otherwise.
        """
        if self.data_frame is not None:
            return True
        else:
            return False


#######################################################################################


######################################################################################
# Emissions Factors Data
######################################################################################
class Emissions_Factors(object):
    """
    A class that encapsulates emissions factor data for various elements related to livestock farming. This includes 
    factors for methane production, nitrogen emissions, and energy use among others. The class provides methods to 
    retrieve specific emissions factors based on livestock types and activities.

    Attributes:
        data_frame (pandas.DataFrame): A DataFrame containing all the emissions factors data.
        emissions_factors (dict): A dictionary mapping emissions factor names to their values.

    Parameters:
        data (pandas.DataFrame): The DataFrame containing emissions factors data. Each row represents a different 
                                 set of factors and includes columns for each type of emissions factor.

    Methods:
        Each 'get' method corresponds to a specific type of emissions factor, allowing for easy retrieval of data 
        for use in calculations. For example, get_ef_net_energy_for_maintenance_non_lactating_cow() returns the 
        energy required for maintenance of non-lactating cows.

    """
    def __init__(self, data):
        self.data_frame = data

        self.emissions_factors = {}

        for _, row in self.data_frame.iterrows():
            ef_net_energy_for_maintenance_non_lactating_cow = row.get(
                "ef_net_energy_for_maintenance_non_lactating_cow"
            )
            ef_net_energy_for_maintenance_lactating_cow = row.get(
                "ef_net_energy_for_maintenance_lactating_cow"
            )
            ef_net_energy_for_maintenance_bulls = row.get(
                "ef_net_energy_for_maintenance_bulls"
            )
            ef_feeding_situation_pasture = row.get("ef_feeding_situation_pasture")
            ef_feeding_situation_large_area = row.get("ef_feeding_situation_large_area")
            ef_feeding_situation_stall = row.get("ef_feeding_situation_stall")
            ef_net_energy_for_growth_females = row.get(
                "ef_net_energy_for_growth_females"
            )
            ef_net_energy_for_growth_castrates = row.get(
                "ef_net_energy_for_growth_castrates"
            )
            ef_net_energy_for_growth_bulls = row.get("ef_net_energy_for_growth_bulls")
            ef_net_energy_for_pregnancy = row.get("ef_net_energy_for_pregnancy")
            ef_fracGASM_total_ammonia_nitrogen_pasture_range_paddock_deposition = row.get(
                "ef_fracGASM_total_ammonia_nitrogen_pasture_range_paddock_deposition"
            )
            ef_cpp_pasture_range_paddock_for_dairy_and_non_dairy_direct_n2o = row.get(
                "ef_cpp_pasture_range_paddock_for_dairy_and_non_dairy_direct_n2o"
            )
            ef_direct_n2o_emissions_soils = row.get("ef_direct_n2o_emissions_soils")
            ef_indirect_n2o_atmospheric_deposition_to_soils_and_water = row.get(
                "ef_indirect_n2o_atmospheric_deposition_to_soils_and_water"
            )
            ef_indirect_n2o_from_leaching_and_runoff = row.get(
                "ef_indirect_n2o_from_leaching_and_runoff"
            )
            ef_mcf_liquid_tank = row.get("ef_mcf_liquid_tank")
            ef_mcf_solid_storage = row.get("ef_mcf_solid_storage")
            ef_mcf_anaerobic_digestion = row.get("ef_mcf_anaerobic_digestion")
            ef_urea = row.get("ef_urea")
            ef_urea_and_nbpt = row.get("ef_urea_and_nbpt")
            ef_nh3_urea = row.get("ef_nh3_urea")
            ef_nh3_urea_and_nbpt = row.get("ef_nh3_urea_and_nbpt")
            ef_frac_leach_runoff = row.get("ef_frac_leach_runoff")
            ef_ammonium_nitrate = row.get("ef_ammonium_nitrate")
            ef_nh3_ammonium_fertilisers = row.get("ef_nh3_ammonium_fertilisers")
            Frac_P_Leach = row.get("Frac_P_Leach")
            ef_urea_co2 = row.get("ef_urea_co2")
            ef_lime_co2 = row.get("ef_lime_co2")
            ef_nex_gross_energy_per_kg_dm = row.get("ef_nex_gross_energy_per_kg_dm")
            ef_nex_protein_to_n = row.get("ef_nex_protein_to_n")
            ef_nex_milk_protein_to_n = row.get("ef_nex_milk_protein_to_n")
            ef_nex_gain_protein_intercept = row.get("ef_nex_gain_protein_intercept")
            ef_nex_gain_protein_neg_slope = row.get("ef_nex_gain_protein_neg_slope")
            ef_prp_n2o_cattle_urine = row.get("ef_prp_n2o_cattle_urine")
            ef_prp_n2o_cattle_dung = row.get("ef_prp_n2o_cattle_dung")
            ef_nex_dung_n_per_kg_dmi_dairy = row.get("ef_nex_dung_n_per_kg_dmi_dairy")
            ef_nex_urine_share_diet_n_slope = row.get("ef_nex_urine_share_diet_n_slope")
            ef_nex_urine_share_intercept = row.get("ef_nex_urine_share_intercept")
            ef_rem_constant = row.get("ef_rem_constant")
            ef_rem_de_slope = row.get("ef_rem_de_slope")
            ef_rem_de_squared = row.get("ef_rem_de_squared")
            ef_rem_de_inverse = row.get("ef_rem_de_inverse")
            ef_reg_constant = row.get("ef_reg_constant")
            ef_reg_de_slope = row.get("ef_reg_de_slope")
            ef_reg_de_squared = row.get("ef_reg_de_squared")
            ef_reg_de_inverse = row.get("ef_reg_de_inverse")
            ef_metabolic_weight_exponent = row.get("ef_metabolic_weight_exponent")
            ef_neg_coefficient = row.get("ef_neg_coefficient")
            ef_neg_gain_exponent = row.get("ef_neg_gain_exponent")
            ef_nel_constant = row.get("ef_nel_constant")
            ef_nel_fat_slope = row.get("ef_nel_fat_slope")
            ef_vs_urinary_energy_fraction = row.get("ef_vs_urinary_energy_fraction")
            ef_vs_ash_fraction = row.get("ef_vs_ash_fraction")
            ef_vs_gross_energy_per_kg_dm = row.get("ef_vs_gross_energy_per_kg_dm")
            ef_manure_b0_dairy_cows = row.get("ef_manure_b0_dairy_cows")
            ef_manure_b0_other_cattle = row.get("ef_manure_b0_other_cattle")
            ef_mcf_pasture = row.get("ef_mcf_pasture")
            ef_tan_fraction_of_n = row.get("ef_tan_fraction_of_n")
            ratio_n2_to_n2o_manure_storage = row.get("ratio_n2_to_n2o_manure_storage")
            ef_p_per_n_excreted = row.get("ef_p_per_n_excreted")
            ef_allocation_live_weight_energy = row.get("ef_allocation_live_weight_energy")
            ef_allocation_milk_energy = row.get("ef_allocation_milk_energy")

            self.emissions_factors = {
                "ef_net_energy_for_maintenance_non_lactating_cow": ef_net_energy_for_maintenance_non_lactating_cow,
                "ef_net_energy_for_maintenance_lactating_cow": ef_net_energy_for_maintenance_lactating_cow,
                "ef_net_energy_for_maintenance_bulls": ef_net_energy_for_maintenance_bulls,
                "ef_feeding_situation_pasture": ef_feeding_situation_pasture,
                "ef_feeding_situation_large_area": ef_feeding_situation_large_area,
                "ef_feeding_situation_stall": ef_feeding_situation_stall,
                "ef_net_energy_for_growth_females": ef_net_energy_for_growth_females,
                "ef_net_energy_for_growth_castrates": ef_net_energy_for_growth_castrates,
                "ef_net_energy_for_growth_bulls": ef_net_energy_for_growth_bulls,
                "ef_net_energy_for_pregnancy": ef_net_energy_for_pregnancy,
                "ef_fracGASM_total_ammonia_nitrogen_pasture_range_paddock_deposition": ef_fracGASM_total_ammonia_nitrogen_pasture_range_paddock_deposition,
                "ef_cpp_pasture_range_paddock_for_dairy_and_non_dairy_direct_n2o": ef_cpp_pasture_range_paddock_for_dairy_and_non_dairy_direct_n2o,
                "ef_direct_n2o_emissions_soils": ef_direct_n2o_emissions_soils,
                "ef_indirect_n2o_atmospheric_deposition_to_soils_and_water": ef_indirect_n2o_atmospheric_deposition_to_soils_and_water,
                "ef_indirect_n2o_from_leaching_and_runoff": ef_indirect_n2o_from_leaching_and_runoff,
                "ef_mcf_liquid_tank": ef_mcf_liquid_tank,
                "ef_mcf_solid_storage": ef_mcf_solid_storage,
                "ef_mcf_anaerobic_digestion": ef_mcf_anaerobic_digestion,
                "ef_urea": ef_urea,
                "ef_urea_and_nbpt": ef_urea_and_nbpt,
                "ef_nh3_urea": ef_nh3_urea,
                "ef_nh3_urea_and_nbpt": ef_nh3_urea_and_nbpt,
                "ef_frac_leach_runoff": ef_frac_leach_runoff,
                "ef_ammonium_nitrate": ef_ammonium_nitrate,
                "ef_nh3_ammonium_fertilisers": ef_nh3_ammonium_fertilisers,
                "ef_Frac_P_Leach": Frac_P_Leach,
                "ef_urea_co2":ef_urea_co2,
                "ef_lime_co2":ef_lime_co2,
                "ef_nex_gross_energy_per_kg_dm": ef_nex_gross_energy_per_kg_dm,
                "ef_nex_protein_to_n": ef_nex_protein_to_n,
                "ef_nex_milk_protein_to_n": ef_nex_milk_protein_to_n,
                "ef_nex_gain_protein_intercept": ef_nex_gain_protein_intercept,
                "ef_nex_gain_protein_neg_slope": ef_nex_gain_protein_neg_slope,
                "ef_prp_n2o_cattle_urine": ef_prp_n2o_cattle_urine,
                "ef_prp_n2o_cattle_dung": ef_prp_n2o_cattle_dung,
                "ef_nex_dung_n_per_kg_dmi_dairy": ef_nex_dung_n_per_kg_dmi_dairy,
                "ef_nex_urine_share_diet_n_slope": ef_nex_urine_share_diet_n_slope,
                "ef_nex_urine_share_intercept": ef_nex_urine_share_intercept,
                "ef_rem_constant": ef_rem_constant,
                "ef_rem_de_slope": ef_rem_de_slope,
                "ef_rem_de_squared": ef_rem_de_squared,
                "ef_rem_de_inverse": ef_rem_de_inverse,
                "ef_reg_constant": ef_reg_constant,
                "ef_reg_de_slope": ef_reg_de_slope,
                "ef_reg_de_squared": ef_reg_de_squared,
                "ef_reg_de_inverse": ef_reg_de_inverse,
                "ef_metabolic_weight_exponent": ef_metabolic_weight_exponent,
                "ef_neg_coefficient": ef_neg_coefficient,
                "ef_neg_gain_exponent": ef_neg_gain_exponent,
                "ef_nel_constant": ef_nel_constant,
                "ef_nel_fat_slope": ef_nel_fat_slope,
                "ef_vs_urinary_energy_fraction": ef_vs_urinary_energy_fraction,
                "ef_vs_ash_fraction": ef_vs_ash_fraction,
                "ef_vs_gross_energy_per_kg_dm": ef_vs_gross_energy_per_kg_dm,
                "ef_manure_b0_dairy_cows": ef_manure_b0_dairy_cows,
                "ef_manure_b0_other_cattle": ef_manure_b0_other_cattle,
                "ef_mcf_pasture": ef_mcf_pasture,
                "ef_tan_fraction_of_n": ef_tan_fraction_of_n,
                "ratio_n2_to_n2o_manure_storage": ratio_n2_to_n2o_manure_storage,
                "ef_p_per_n_excreted": ef_p_per_n_excreted,
                "ef_allocation_live_weight_energy": ef_allocation_live_weight_energy,
                "ef_allocation_milk_energy": ef_allocation_milk_energy,
            }

    def get_ef_net_energy_for_maintenance_non_lactating_cow(self):
        """
        Get the net energy required for maintenance of non-lactating cows.

        Returns:
            float: The net energy required for maintenance of non-lactating cows.
        """
        return self.emissions_factors.get(
            "ef_net_energy_for_maintenance_non_lactating_cow"
        )

    def get_ef_net_energy_for_maintenance_lactating_cow(self):
        """
        Get the net energy required for maintenance of lactating cows.

        Returns:
            float: The net energy required for maintenance of lactating cows.
        """
        return self.emissions_factors.get("ef_net_energy_for_maintenance_lactating_cow")

    def get_ef_net_energy_for_maintenance_bulls(self):
        """
        Get the net energy required for maintenance of bulls.

        Returns:
            float: The net energy required for maintenance of bulls.
        """
        return self.emissions_factors.get("ef_net_energy_for_maintenance_bulls")

    def get_ef_feeding_situation_pasture(self):
        """
        Get the coefficient for feeding situations on pasture.

        Returns:
            float: The coefficient for feeding situations on pasture.
        """
        return self.emissions_factors.get("ef_feeding_situation_pasture")

    def get_ef_feeding_situation_large_area(self):
        """
        Get the coefficientfor feeding situations on large areas.

        Returns:
            float: The coefficient for feeding situations on large areas.
        """
        return self.emissions_factors.get("ef_feeding_situation_large_area")

    def get_ef_feeding_situation_stall(self):
        """
        Get the coefficient for feeding situations in stalls.

        Returns:
            float: The coefficient for feeding situations in stalls.
        """
        return self.emissions_factors.get("ef_feeding_situation_stall")

    def get_ef_net_energy_for_growth_females(self):
        """
        Get the net energy required for growth females.

        Returns:
            float: The net energy required for growth for females
        """
        return self.emissions_factors.get("ef_net_energy_for_growth_females")

    def get_ef_net_energy_for_growth_castrates(self):
        """
        Get the net energy required for growth of castrates.

        Returns:
            float: The net energy required for growth of castrates.
        """
        return self.emissions_factors.get("ef_net_energy_for_growth_castrates")

    def get_ef_net_energy_for_growth_bulls(self):
        """
        Get the net energy required for growth of bulls.

        Returns:
            float: The net energy required for growth of bulls.
        """
        return self.emissions_factors.get("ef_net_energy_for_growth_bulls")

    def get_ef_net_energy_for_pregnancy(self):
        """
        Get the net energy required for pregnancy.

        Returns:
            float: The net energy required for pregnancy.
        """
        return self.emissions_factors.get("ef_net_energy_for_pregnancy")

    def get_ef_fracGASM_total_ammonia_nitrogen_pasture_range_paddock_deposition(self):
        """
        Get the emissions factor for total ammonia nitrogen pasture range paddock deposition.

        Returns:
            float: The emissions factor for total ammonia nitrogen pasture range paddock deposition.
        """
        return self.emissions_factors.get(
            "ef_fracGASM_total_ammonia_nitrogen_pasture_range_paddock_deposition"
        )

    def get_ef_cpp_pasture_range_paddock_for_dairy_and_non_dairy_direct_n2o(self):
        """
        Get the emissions factor for pasture range paddock for dairy and non-dairy direct N2O.

        Returns:
            float: The emissions factor for pasture range paddock for dairy and non-dairy direct N2O.
        """
        return self.emissions_factors.get(
            "ef_cpp_pasture_range_paddock_for_dairy_and_non_dairy_direct_n2o"
        )

    def get_ef_direct_n2o_emissions_soils(self):
        """
        Get the emissions factor for direct N2O emissions from soils.

        Returns:
            float: The emissions factor for direct N2O emissions from soils.
        """
        return self.emissions_factors.get("ef_direct_n2o_emissions_soils")

    def get_ef_indirect_n2o_atmospheric_deposition_to_soils_and_water(self):
        """
        Get the emissions factor for indirect N2O atmospheric deposition to soils and water.

        Returns:
            float: The emissions factor for indirect N2O atmospheric deposition to soils and water.
        """
        return self.emissions_factors.get(
            "ef_indirect_n2o_atmospheric_deposition_to_soils_and_water"
        )

    def get_ef_indirect_n2o_from_leaching_and_runoff(self):
        """
        Get the emissions factor for indirect N2O from leaching and runoff.

        Returns:
            float: The emissions factor for indirect N2O from leaching and runoff.
        """
        return self.emissions_factors.get("ef_indirect_n2o_from_leaching_and_runoff")

    def get_ef_mcf_liquid_tank(self):
        """
        Get the emissions factor for MCF liquid tank.

        Returns:
            float: The emissions factor for MCF liquid tank.
        """
        return self.emissions_factors.get("ef_mcf_liquid_tank")

    def get_ef_mcf_solid_storage(self):
        """
        Get the emissions factor for MCF solid storage.

        Returns:
            float: The emissions factor for MCF solid storage.
        """
        return self.emissions_factors.get("ef_mcf_solid_storage")

    def get_ef_mcf_anaerobic_digestion(self):
        """
        Get the emissions factor for MCF anaerobic digestion.

        Returns:
            float: The emissions factor for MCF anaerobic digestion.
        """
        return self.emissions_factors.get("ef_mcf_anaerobic_digestion")

    def get_ef_urea(self):
        """
        Get the emissions factor for urea.

        Returns:
            float: The emissions factor for urea.
        """
        return self.emissions_factors.get("ef_urea")

    def get_ef_urea_and_nbpt(self):
        """
        Get the emissions factor for urea and NBPT.

        Returns:
            float: The emissions factor for urea and NBPT.
        """
        return self.emissions_factors.get("ef_urea_and_nbpt")

    def get_ef_nh3_urea(self):
        """
        Get the NH3 lost from urea, as printed: g NH3 per kg N applied (IIR 2026 Annex E Table E.8). NH3 only.

        Before 0.4.0: ``get_ef_fracGASF_urea_fertilisers_to_nh3_and_nox`` (0.45 kg N per kg N).

        Returns:
            float: g NH3 (kg N)-1.
        """
        return self.emissions_factors.get("ef_nh3_urea")

    def get_ef_nh3_urea_and_nbpt(self):
        """
        Get the NH3 lost from protected (stabilised) urea, as printed: g NH3 per kg N applied (IIR 2026 Annex E
        Table E.8). NH3 only.

        Before 0.4.0: ``get_ef_fracGASF_urea_and_nbpt_to_nh3_and_nox`` (0.09675 kg N per kg N).

        Returns:
            float: g NH3 (kg N)-1.
        """
        return self.emissions_factors.get("ef_nh3_urea_and_nbpt")

    @staticmethod
    def _deprecated_nh3_fraction(old, new, printed):
        """kg NH3-N per kg N from a value printed as g NH3 per kg N, for the getters renamed in 0.4.0."""
        warnings.warn(f"{old} is deprecated since cattle_lca 0.4.0 (NH3 only, no NOx); use {new}, which gives "
                      "g NH3 per kg N as printed", DeprecationWarning, stacklevel=3)
        return printed / units.G_PER_KG / units.NH3_N_TO_NH3

    def get_ef_fracGASF_urea_fertilisers_to_nh3_and_nox(self):
        """Deprecated (0.4.0): kg NH3-N per kg N from urea. Use :meth:`get_ef_nh3_urea` (g NH3 per kg N)."""
        return self._deprecated_nh3_fraction(
            "get_ef_fracGASF_urea_fertilisers_to_nh3_and_nox", "get_ef_nh3_urea", self.get_ef_nh3_urea())

    def get_ef_fracGASF_urea_and_nbpt_to_nh3_and_nox(self):
        """Deprecated (0.4.0): kg NH3-N per kg N from protected urea. Use :meth:`get_ef_nh3_urea_and_nbpt`."""
        return self._deprecated_nh3_fraction(
            "get_ef_fracGASF_urea_and_nbpt_to_nh3_and_nox", "get_ef_nh3_urea_and_nbpt",
            self.get_ef_nh3_urea_and_nbpt())

    def get_ef_frac_leach_runoff(self):
        """
        Get the fraction of leaching and runoff.

        Returns:
            float: The fraction of leaching and runoff.
        """
        return self.emissions_factors.get("ef_frac_leach_runoff")

    def get_ef_ammonium_nitrate(self):
        """
        Get the emissions factor for ammonium nitrate.

        Returns:
            float: The emissions factor for ammonium nitrate.
        """
        return self.emissions_factors.get("ef_ammonium_nitrate")

    def get_ef_nh3_ammonium_fertilisers(self):
        """
        Get the NH3 lost from CAN and other non-urea N fertiliser, as printed: g NH3 per kg N applied (IIR 2026
        Annex E Table E.8). NH3 only.

        Before 0.4.0: ``get_ef_fracGASF_ammonium_fertilisers_to_nh3_and_nox`` (0.02 kg N per kg N).

        Returns:
            float: g NH3 (kg N)-1.
        """
        return self.emissions_factors.get("ef_nh3_ammonium_fertilisers")

    def get_ef_fracGASF_ammonium_fertilisers_to_nh3_and_nox(self):
        """Deprecated (0.4.0): kg NH3-N per kg N from CAN. Use :meth:`get_ef_nh3_ammonium_fertilisers`."""
        return self._deprecated_nh3_fraction(
            "get_ef_fracGASF_ammonium_fertilisers_to_nh3_and_nox", "get_ef_nh3_ammonium_fertilisers",
            self.get_ef_nh3_ammonium_fertilisers())

    def get_ef_Frac_P_Leach(self):
        """
        Get the fraction of phosphorus leaching.

        Returns:
            float: The fraction of phosphorus leaching.
        """
        return self.emissions_factors.get("ef_Frac_P_Leach")
    
    def get_ef_urea_co2(self):
        """
        Get the co2 emissions factor for urea.

        Returns:
            float: The co2 emissions factor for urea.
        """
        return self.emissions_factors.get("ef_urea_co2")
    
    def get_ef_lime_co2(self):
        """
        Get the co2 emissions factor for lime.

        Returns:
            float: The co2 emissions factor for lime.
        """
        return self.emissions_factors.get("ef_lime_co2")

    def get_ef_nex_gross_energy_per_kg_dm(self):
        """
        Gross energy per kg dietary dry matter used for N intake (MJ/kg DM; NID Eq 10.32).

        Returns:
            float: The factor.
        """
        return self.emissions_factors.get("ef_nex_gross_energy_per_kg_dm")

    def get_ef_nex_protein_to_n(self):
        """
        Conversion from protein to N (kg protein/kg N; NID Eq 10.32, 10.33).

        Returns:
            float: The factor.
        """
        return self.emissions_factors.get("ef_nex_protein_to_n")

    def get_ef_nex_milk_protein_to_n(self):
        """
        Conversion from milk protein to milk N (kg protein/kg N; NID Eq 10.33).

        Returns:
            float: The factor.
        """
        return self.emissions_factors.get("ef_nex_milk_protein_to_n")

    def get_ef_nex_gain_protein_intercept(self):
        """
        Constant 268 in the weight-gain protein term (268 - 7.03 NEg/WG) (NID Eq 10.33).

        Returns:
            float: The factor.
        """
        return self.emissions_factors.get("ef_nex_gain_protein_intercept")

    def get_ef_nex_gain_protein_neg_slope(self):
        """
        Coefficient 7.03 in the weight-gain protein term (268 - 7.03 NEg/WG) (NID Eq 10.33).

        Returns:
            float: The factor.
        """
        return self.emissions_factors.get("ef_nex_gain_protein_neg_slope")

    def get_ef_prp_n2o_cattle_urine(self):
        """
        EF3, direct N2O from urine N deposited by grazing cattle (kg N2O-N (kg N)-1); NID 2026 Table 5.6, p. 183 (Krol et al. 2016).

        Returns:
            float: The value.
        """
        return self.emissions_factors.get("ef_prp_n2o_cattle_urine")

    def get_ef_prp_n2o_cattle_dung(self):
        """
        EF3, direct N2O from dung N deposited by grazing cattle (kg N2O-N (kg N)-1); NID 2026 Table 5.6, p. 183 (Krol et al. 2016).

        Returns:
            float: The value.
        """
        return self.emissions_factors.get("ef_prp_n2o_cattle_dung")

    def get_ef_nex_dung_n_per_kg_dmi_dairy(self):
        """
        Dairy cows: N in dung per kg dry matter eaten (kg N (kg DM)-1); NID 2026 Annex 3.3.E, p. 366 (Burke et al. 2008).

        Returns:
            float: The value.
        """
        return self.emissions_factors.get("ef_nex_dung_n_per_kg_dmi_dairy")

    def get_ef_nex_urine_share_diet_n_slope(self):
        """
        Other cattle: urine share of N excreted = slope x % N in diet + intercept ((% N in diet)-1); NID 2026 Annex 3.3.E, p. 366 (De Prado et al. 2006).

        Returns:
            float: The value.
        """
        return self.emissions_factors.get("ef_nex_urine_share_diet_n_slope")

    def get_ef_nex_urine_share_intercept(self):
        """
        Other cattle: urine share of N excreted = slope x % N in diet + intercept (dimensionless); NID 2026 Annex 3.3.E, p. 366 (De Prado et al. 2006).

        Returns:
            float: The value.
        """
        return self.emissions_factors.get("ef_nex_urine_share_intercept")

    def get_ef_rem_constant(self):
        """
        REM constant (Eq 10.14) (dimensionless).

        Returns:
            float: The value.
        """
        return self.emissions_factors.get("ef_rem_constant")

    def get_ef_rem_de_slope(self):
        """
        REM coefficient on digestible energy (Eq 10.14) (10^-3 (% DE)-1).

        Returns:
            float: The value.
        """
        return self.emissions_factors.get("ef_rem_de_slope")

    def get_ef_rem_de_squared(self):
        """
        REM coefficient on digestible energy squared (Eq 10.14) (10^-5 (% DE)-2).

        Returns:
            float: The value.
        """
        return self.emissions_factors.get("ef_rem_de_squared")

    def get_ef_rem_de_inverse(self):
        """
        REM coefficient on 1 / digestible energy (Eq 10.14) (% DE).

        Returns:
            float: The value.
        """
        return self.emissions_factors.get("ef_rem_de_inverse")

    def get_ef_reg_constant(self):
        """
        REG constant (Eq 10.15) (dimensionless).

        Returns:
            float: The value.
        """
        return self.emissions_factors.get("ef_reg_constant")

    def get_ef_reg_de_slope(self):
        """
        REG coefficient on digestible energy (Eq 10.15) (10^-3 (% DE)-1).

        Returns:
            float: The value.
        """
        return self.emissions_factors.get("ef_reg_de_slope")

    def get_ef_reg_de_squared(self):
        """
        REG coefficient on digestible energy squared (Eq 10.15) (10^-5 (% DE)-2).

        Returns:
            float: The value.
        """
        return self.emissions_factors.get("ef_reg_de_squared")

    def get_ef_reg_de_inverse(self):
        """
        REG coefficient on 1 / digestible energy (Eq 10.15) (% DE).

        Returns:
            float: The value.
        """
        return self.emissions_factors.get("ef_reg_de_inverse")

    def get_ef_metabolic_weight_exponent(self):
        """
        Exponent on live weight (Eq 10.3) and on relative weight (Eq 10.6) (dimensionless).

        Returns:
            float: The value.
        """
        return self.emissions_factors.get("ef_metabolic_weight_exponent")

    def get_ef_neg_coefficient(self):
        """
        Coefficient in net energy for growth (Eq 10.6) (dimensionless).

        Returns:
            float: The value.
        """
        return self.emissions_factors.get("ef_neg_coefficient")

    def get_ef_neg_gain_exponent(self):
        """
        Exponent on daily weight gain in net energy for growth (Eq 10.6) (dimensionless).

        Returns:
            float: The value.
        """
        return self.emissions_factors.get("ef_neg_gain_exponent")

    def get_ef_nel_constant(self):
        """
        Net energy for lactation, constant (Eq 10.8) (MJ (kg milk)-1).

        Returns:
            float: The value.
        """
        return self.emissions_factors.get("ef_nel_constant")

    def get_ef_nel_fat_slope(self):
        """
        Net energy for lactation, coefficient on milk fat (Eq 10.8) (MJ (kg milk)-1 (% fat)-1).

        Returns:
            float: The value.
        """
        return self.emissions_factors.get("ef_nel_fat_slope")

    def get_ef_vs_urinary_energy_fraction(self):
        """
        UE, urinary energy in volatile solids (Eq 10.24) (fraction of GE).

        Returns:
            float: The value.
        """
        return self.emissions_factors.get("ef_vs_urinary_energy_fraction")

    def get_ef_vs_ash_fraction(self):
        """
        ASH, ash content of manure in volatile solids (Eq 10.24) (fraction of dry matter intake).

        Returns:
            float: The value.
        """
        return self.emissions_factors.get("ef_vs_ash_fraction")

    def get_ef_vs_gross_energy_per_kg_dm(self):
        """
        Gross energy per kg dietary dry matter in volatile solids (Eq 10.24) (MJ (kg DM)-1).

        Returns:
            float: The value.
        """
        return self.emissions_factors.get("ef_vs_gross_energy_per_kg_dm")

    def get_ef_manure_b0_dairy_cows(self):
        """
        B0, maximum methane from manure (Eq 10.23), dairy cows, stored manure and dung at pasture (m3 CH4 (kg VS)-1).

        Returns:
            float: The value.
        """
        return self.emissions_factors.get("ef_manure_b0_dairy_cows")

    def get_ef_manure_b0_other_cattle(self):
        """
        B0, maximum methane from manure (Eq 10.23), all other cattle, stored manure and dung at pasture (m3 CH4 (kg VS)-1).

        Returns:
            float: The value.
        """
        return self.emissions_factors.get("ef_manure_b0_other_cattle")

    def get_ef_mcf_pasture(self):
        """
        MCF, dung deposited at pasture (fraction).

        Returns:
            float: The value.
        """
        return self.emissions_factors.get("ef_mcf_pasture")

    def get_ef_tan_fraction_of_n(self):
        """
        Ammoniacal N (TAN) as a share of N, at pasture, in the house, in the store and at spreading (kg TAN (kg N)-1).

        Returns:
            float: The value.
        """
        return self.emissions_factors.get("ef_tan_fraction_of_n")

    def get_ratio_n2_to_n2o_manure_storage(self):
        """
        Get the N2 lost from stored manure per kg of its direct N2O (IPCC 2019 Refinement, Eq 10.34b and Table 10.23).

        Returns:
            float: kg N2-N (kg N2O-N)-1.
        """
        return self.emissions_factors.get("ratio_n2_to_n2o_manure_storage")

    def get_ef_p_per_n_excreted(self):
        """
        P excreted per kg N excreted (1.8 / 5) (kg P (kg N)-1).

        Returns:
            float: The value.
        """
        return self.emissions_factors.get("ef_p_per_n_excreted")

    def get_ef_allocation_live_weight_energy(self):
        """
        Energy in live weight sold, for milk / meat allocation (MJ (kg live weight)-1).

        Returns:
            float: The value.
        """
        return self.emissions_factors.get("ef_allocation_live_weight_energy")

    def get_ef_allocation_milk_energy(self):
        """
        Energy in milk sold, for milk / meat allocation (MJ (kg milk)-1).

        Returns:
            float: The value.
        """
        return self.emissions_factors.get("ef_allocation_milk_energy")

    def get_data(self):
        """
        Get the DataFrame containing the emissions factors data.

        Returns:
            pandas.DataFrame: The DataFrame containing the emissions factors data.
        """
        return self.data_frame

    def is_loaded(self):
        """
        Check if the emissions factors data has been successfully loaded.

        Returns:
            bool: True if the data has been loaded, False otherwise.
        """
        if self.data_frame is not None:
            return True
        else:
            return False


#######################################################################################


class Grass(object):
    """
    Represents the data and functionality related to various types of grass.

    Attributes:
        data_frame (pandas.DataFrame): A DataFrame containing grass data.
        grasses (dict): A dictionary storing information for each grass genus, 
                        including its forage dry matter digestibility, crude protein, 
                        and gross energy values.

    Methods:
        average(property): Calculates the average value of a specified property 
                           (e.g., dry matter digestibility) across all grasses.
        get_forage_dry_matter_digestibility(forage): Returns the dry matter 
                                                      digestibility for a given forage.
        get_crude_protein(forage): Returns the crude protein value for a given forage.
        get_gross_energy_mje_dry_matter(forage): Returns the gross energy (in MJ per 
                                                 dry matter) for a given forage.
        get_data(): Returns the original data frame used to create the instance.
        is_loaded(): Checks whether the data frame is loaded successfully.
    """
    def average(self, property):
        values = [
            row.get(property)
            for _, row in self.data_frame.iterrows()
            if pandas.notna(row.get(property))
        ]

        return sum(values) / len(values)

    def __init__(self, data):
        self.data_frame = data

        self.grasses = {}

        for _, row in self.data_frame.iterrows():
            genus = row.get("grass_genus".lower())
            dmd = row.get("forage_dry_matter_digestibility")
            cp = row.get("crude_protein")
            ge = row.get("gross_energy")

            self.grasses[genus] = {
                "forage_dry_matter_digestibility": dmd,
                "crude_protein": cp,
                "gross_energy": ge,
            }

        # Pre-compute averages
        self.grasses["average"] = {
            "forage_dry_matter_digestibility": self.average(
                "forage_dry_matter_digestibility"
            ),
            "crude_protein": self.average("crude_protein"),
            "gross_energy": self.average("gross_energy"),
        }

    def get_forage_dry_matter_digestibility(self, forage):
        """
        Get the dry matter digestibility for a given forage.

        Args:
            forage (str): The name of the forage.

        Returns:
            float: The dry matter digestibility for the specified forage.
        """
        return self.grasses.get(forage).get("forage_dry_matter_digestibility")

    def get_crude_protein(self, forage):
        """
        Get the crude protein value for a given forage.

        Args:
            forage (str): The name of the forage.

        Returns:
            float: The crude protein value for the specified forage.
        """
        return self.grasses.get(forage).get("crude_protein")

    def get_gross_energy_mje_dry_matter(self, forage):
        """
        Get the gross energy (in MJ per dry matter) for a given forage.

        Args:
            forage (str): The name of the forage.

        Returns:
            float: The gross energy for the specified forage.
        """
        return self.grasses.get(forage).get("gross_energy")

    def get_data(self):
        """
        Get the DataFrame containing the grass data.

        Returns:
            pandas.DataFrame: The DataFrame containing the grass data.
        """
        return self.data_frame

    def is_loaded(self):
        """
        Check if the grass data has been successfully loaded.

        Returns:
            bool: True if the data has been loaded, False otherwise.
        """
        if self.data_frame is not None:
            return True
        else:
            return False


#######################################################################################
# concentrate file class
########################################################################################
class Concentrate(object):
    """
    Represents the data and functionality related to various types of animal feed concentrates.

    Attributes:
        data_frame (pandas.DataFrame): A DataFrame containing concentrate data.
        concentrates (dict): A dictionary storing information for each type of concentrate,
                             including its dry matter digestibility, digestible energy, crude protein,
                             gross energy, CO2 equivalents, and PO4 equivalents.

    Methods:
        average(property): Calculates the average value of a specified property (e.g., dry matter digestibility)
                           across all concentrates.
        get_con_dry_matter_digestibility(concentrate): Returns the dry matter digestibility for a given concentrate.
        get_con_digestible_energy(concentrate): Returns the digestible energy proportion for a given concentrate.
        get_con_crude_protein(concentrate): Returns the crude protein value for a given concentrate.
        get_gross_energy_mje_dry_matter(concentrate): Returns the gross energy (in MJ per dry matter) for a given concentrate.
        get_con_co2_e(concentrate): Returns the CO2 equivalents for a given concentrate.
        get_con_po4_e(concentrate): Returns the PO4 equivalents for a given concentrate.
        get_data(): Returns the original data frame used to create the instance.
        is_loaded(): Checks whether the data frame is loaded successfully.
    """
    def average(self, property):
        values = [
            row.get(property)
            for _, row in self.data_frame.iterrows()
            if pandas.notna(row.get(property))
        ]

        try:
            return sum(values) / len(values)
        except ZeroDivisionError as err:
            pass

    def __init__(self, data):
        self.data_frame = data

        self.concentrates = {}

        for _, row in self.data_frame.iterrows():
            con_type = row.get("con_type".lower())
            con_dmd = row.get("con_dry_matter_digestibility")
            con_de = row.get("con_digestible_energy")
            con_cp = row.get("con_crude_protein")
            con_gross_energy = row.get("gross_energy_mje_dry_matter")
            con_co2_e = row.get("con_co2_e")
            con_po4_e = row.get("con_po4_e")

            self.concentrates[con_type] = {
                "con_dry_matter_digestibility": con_dmd,
                "con_digestible_energy": con_de,
                "con_crude_protein": con_cp,
                "gross_energy_mje_dry_matter": con_gross_energy,
                "con_co2_e": con_co2_e,
                "con_po4_e": con_po4_e,
            }

        # Pre-compute averages
        self.concentrates["average"] = {
            "con_dry_matter_digestibility": self.average(
                "con_dry_matter_digestibility"
            ),
            "con_digestible_energy": self.average("con_digestible_energy"),
            "con_crude_protein": self.average("con_crude_protein"),
        }

    def get_con_dry_matter_digestibility(self, concentrate):
        """
        Get the dry matter digestibility for a given concentrate.

        Args:
            concentrate (str): The name of the concentrate.

        Returns:
            float: The dry matter digestibility for the specified concentrate.
        """
        return self.concentrates.get(concentrate).get("con_dry_matter_digestibility")

    def get_con_digestible_energy(self, concentrate):
        """
        Get the digestible energy proportion for a given concentrate.

        Args:
            concentrate (str): The name of the concentrate.

        Returns:
            float: The digestible energy proportion for the specified concentrate.
        """
        return self.concentrates.get(concentrate).get("con_digestible_energy")

    def get_con_crude_protein(self, concentrate):
        """
        Get the crude protein value for a given concentrate.

        Args:
            concentrate (str): The name of the concentrate.

        Returns:
            float: The crude protein value for the specified concentrate.
        """
        return self.concentrates.get(concentrate).get("con_crude_protein")

    def get_gross_energy_mje_dry_matter(self, concentrate):
        """
        Get the gross energy (in MJ per dry matter) for a given concentrate.

        Args:
            concentrate (str): The name of the concentrate.
            
        Returns:
            float: The gross energy for the specified concentrate.
        """
        return self.concentrates.get(concentrate).get("gross_energy_mje_dry_matter")

    def get_con_co2_e(self, concentrate):
        """
        Get the CO2 equivalents for a given concentrate.

        Args:
            concentrate (str): The name of the concentrate.

        Returns:
            float: The CO2 equivalents for the specified concentrate.
        """
        return self.concentrates.get(concentrate).get("con_co2_e")

    def get_con_po4_e(self, concentrate):
        """
        Get the PO4 equivalents for a given concentrate.

        Args:
            concentrate (str): The name of the concentrate.

        Returns:
            float: The PO4 equivalents for the specified concentrate.
        """
        return self.concentrates.get(concentrate).get("con_po4_e")

    def get_data(self):
        """
        Get the DataFrame containing the concentrate data.

        Returns:
            pandas.DataFrame: The DataFrame containing the concentrate data.
        """
        return self.data_frame

    def is_loaded(self):
        """
        Check if the concentrate data has been successfully loaded.

        Returns:
            bool: True if the data has been loaded, False otherwise.
        """
        if self.data_frame is not None:
            return True
        else:
            return False


########################################################################################
# Upstream class
########################################################################################
class Upstream(object):
    """
    Represents upstream data for various inputs in an agricultural context.

    Attributes:
        data_frame (pandas.DataFrame): A DataFrame containing upstream data.
        upstream (dict): A dictionary storing upstream data for each type, 
                         including functional units, CO2 equivalents, PO4 equivalents, 
                         SO2 equivalents, net calorific value, and antimony equivalents.

    Methods:
        get_upstream_fu(upstream): Returns the functional unit for a given upstream type.
        get_upstream_kg_co2e(upstream): Returns the kg of CO2 equivalents for a given upstream type.
        get_upstream_kg_po4e(upstream): Returns the kg of PO4 equivalents for a given upstream type.
        get_upstream_kg_so2e(upstream): Returns the kg of SO2 equivalents for a given upstream type.
        get_upstream_mje(upstream): Returns net calorific value in MJ for a given upstream type.
        get_upstream_kg_sbe(upstream): Returns the kg of antimony equivalents for a given upstream type.
        get_data(): Returns the original data frame from which the upstream data is derived.
        is_loaded(): Checks whether the data frame is loaded successfully.
    """
    def __init__(self, data):
        self.data_frame = data

        self.upstream = {}

        for _, row in self.data_frame.iterrows():
            upstream_type = row.get("upstream_type".lower())
            upstream_fu = row.get("upstream_fu")
            upstream_kg_co2e = row.get("upstream_kg_co2e")
            upstream_kg_po4e = row.get("upstream_kg_po4e")
            upstream_kg_so2e = row.get("upstream_kg_so2e")
            upstream_mje = row.get("upstream_mje")
            upstream_kg_sbe = row.get("upstream_kg_sbe")

            self.upstream[upstream_type] = {
                "upstream_fu": upstream_fu,
                "upstream_kg_co2e": upstream_kg_co2e,
                "upstream_kg_po4e": upstream_kg_po4e,
                "upstream_kg_so2e": upstream_kg_so2e,
                "upstream_mje": upstream_mje,
                "upstream_kg_sbe": upstream_kg_sbe,
            }

    def get_upstream_fu(self, upstream):
        """
        Get the functional unit for a given upstream type.

        Args:
            upstream (str): The name of the upstream type.

        Returns:
            float: The functional unit for the specified upstream type.
        """
        return self.upstream.get(upstream).get("upstream_fu")

    def get_upstream_kg_co2e(self, upstream):
        """
        Get the kg of CO2 equivalents for a given upstream type.

        Args:
            upstream (str): The name of the upstream type.

        Returns:
            float: The kg of CO2 equivalents for the specified upstream type.
        """
        return self.upstream.get(upstream).get("upstream_kg_co2e")

    def get_upstream_kg_po4e(self, upstream):
        """
        Get the kg of PO4 equivalents for a given upstream type.

        Args:
            upstream (str): The name of the upstream type.

        Returns:
            float: The kg of PO4 equivalents for the specified upstream type.
        """
        return self.upstream.get(upstream).get("upstream_kg_po4e")

    def get_upstream_kg_so2e(self, upstream):
        """
        Get the kg of SO2 equivalents for a given upstream type.

        Args:
            upstream (str): The name of the upstream type.

        Returns:
            float: The kg of SO2 equivalents for the specified upstream type.
        """
        return self.upstream.get(upstream).get("upstream_kg_so2e")

    def get_upstream_mje(self, upstream):
        """
        Get the net calorific value in MJ for a given upstream type.

        Args:
            upstream (str): The name of the upstream type.

        Returns:
            float: The net calorific value in MJ for the specified upstream type.
        """
        return self.upstream.get(upstream).get("upstream_mje")

    def get_upstream_kg_sbe(self, upstream):
        """
        Get the kg of antimony equivalents for a given upstream type.

        Args:
            upstream (str): The name of the upstream type.

        Returns:
            float: The kg of antimony equivalents for the specified upstream type.
        """
        return self.upstream.get(upstream).get("upstream_kg_sbe")

    def get_data(self):
        """
        Get the DataFrame containing the upstream data.

        Returns:
            pandas.DataFrame: The DataFrame containing the upstream data.
        """
        return self.data_frame

    def is_loaded(self):
        """
        Check if the upstream data has been successfully loaded.

        Returns:
            bool: True if the data has been loaded, False otherwise.
        """
        if self.data_frame is not None:
            return True
        else:
            return False


#############################################################################################


def load_grass_data():
    """
    Load the grass data.

    Returns:
        Grass: An instance of the Grass class containing the grass data.
    """
    return Grass()


def load_concentrate_data():
    """
    Load the concentrate data.

    Returns:
        Concentrate: An instance of the Concentrate class containing the concentrate data.
    """
    return Concentrate()


def load_upstream_data():
    """
    Load the upstream data.

    Returns:
        Upstream: An instance of the Upstream class containing the upstream data.
    """
    return Upstream()


def load_emissions_factors_data():
    """
    Load the emissions factors data.

    Returns:
        EmissionsFactors: An instance of the EmissionsFactors class containing the emissions factors data.
    """
    return Emissions_Factors()


def load_animal_features_data():
    """
    Load the animal features data.

    Returns:
        AnimalFeatures: An instance of the AnimalFeatures class containing the animal features data.
    """
    return Animal_Features()


def load_farm_data(farm_data_frame):
    """
    Load the farm data.

    Args:
        farm_data_frame (pandas.DataFrame): The DataFrame containing the farm data.

    Returns:
        dict: A dictionary containing the farm data.
    """
    scenario_list = []

    for _, row in farm_data_frame.iterrows():
        data = dict([(x, row.get(x)) for x in row.keys()])
        scenario_list.append(Farm(data))

    return dict(enumerate(scenario_list))


def load_livestock_data(animal_data_frame):
    """
    Load the livestock data.

    Args:
        animal_data_frame (pandas.DataFrame): The DataFrame containing the livestock data.

    Returns:
        dict: A dictionary containing the livestock data.
    """
    # 1. Load each animal category into an object

    categories = []

    for _, row in animal_data_frame.iterrows():
        data = dict([(x, row.get(x)) for x in row.keys()])
        categories.append(AnimalCategory(data))

    # 2. Aggregate the animal categories into collection based on the farm ID

    collections = {}

    for category in categories:
        farm_id = category.farm_id
        cohort = category.cohort

        if farm_id not in collections:
            collections[farm_id] = {cohort: category}
        else:
            collections[farm_id][cohort] = category

    # 3. Convert the raw collection data into animal collection objects

    collection_objects = {}

    for farm_id, raw_data in collections.items():
        collection_objects[farm_id] = {"animals": AnimalCollection(raw_data)}

    return collection_objects


def print_livestock_data(data):
    """
    Print the livestock data.

    Args:
        data (dict): A dictionary containing the livestock data.
    """
    for _, key in enumerate(data):
        for animal in data[key].keys():
            for cohort in data[key][animal].__dict__.keys():
                for attribute in (
                    data[key][animal].__getattribute__(cohort).__dict__.keys()
                ):
                    print(
                        f"{cohort}: {attribute} = {data[key][animal].__getattribute__(cohort).__getattribute__(attribute)}"
                    )


class CharacterisationFactors(object):
    """
    Characterisation factors of one method: the weights that turn an emission (kg) into an impact score.
    Kept apart from the emission factors (owner, 2026-12-14). One row per factor: category, flow, compartment,
    location, unit, value, with its status and source.

    Args:
        data (pd.DataFrame): A characterisation factor table (e.g. characterisation_factors_cml).
    """

    def __init__(self, data):
        self.data_frame = data

    def get_factor(self, category, flow, compartment):
        """
        Returns the factor for a flow (e.g. "ammonia") emitted to a compartment (e.g. "air") in an impact
        category (e.g. "eutrophication").

        Raises:
            KeyError: if the table has no such factor.
        """
        d = self.data_frame
        rows = d[(d["category"] == category) & (d["flow"] == flow) & (d["compartment"] == compartment)]
        if len(rows) != 1:
            raise KeyError(f"no single factor for {category}, {flow}, {compartment}")
        return rows["value"].iloc[0]

    def get_data(self):
        """
        Returns the DataFrame of factors.
        """
        return self.data_frame


class MethaneConversionFactors(object):
    """
    The share of feed energy lost as enteric CH4 (Ym), IPCC 2019 Refinement, Vol 4 Ch 10, Table 10.12: one row per
    animal group, milk level and diet.

    Args:
        data (pd.DataFrame): The methane_conversion_factors table, one country.
    """

    def __init__(self, data):
        self.data_frame = data

    def get_milk_level(self, milk_kg_per_year):
        """
        Returns the milk level of a dairy cow: "low", "medium" (both limits included) or "high".
        """
        d = self.data_frame
        medium = d[(d["animal_group"] == "dairy_cows") & (d["milk_level"] == "medium")].iloc[0]
        if milk_kg_per_year < medium["milk_from"]:
            return "low"
        if milk_kg_per_year > medium["milk_to"]:
            return "high"
        return "medium"

    def get_factor(self, animal_group, milk_level="any", diet=None):
        """
        Returns Ym (fraction of gross energy) of an animal group ("dairy_cows" or "other_cattle") at a milk level,
        for the default diet of the table or for the diet asked for.

        Raises:
            KeyError: if the table has no such row.
        """
        d = self.data_frame
        rows = d[(d["animal_group"] == animal_group) & (d["milk_level"] == milk_level)]
        rows = rows[rows["is_default"] == 1] if diet is None else rows[rows["diet"] == diet]
        if len(rows) != 1:
            raise KeyError(f"no single methane conversion factor for {animal_group}, {milk_level}, {diet}")
        return float(rows["methane_conversion_factor"].iloc[0])

    def get_data(self):
        """
        Returns the DataFrame of factors.
        """
        return self.data_frame


class FactorsByCohort(object):
    """
    A table of factors with one row per name (a manure store or a spreading method) and cohort. The row of the cohort is used; where there
    is none, the row for all animals.

    Args:
        data (pd.DataFrame): The table, one country.
    """

    name_column = "mm_storage"

    def __init__(self, data):
        self.data_frame = data

    def _usable(self):
        """
        Returns the rows that can be named in the input file.
        """
        return self.data_frame

    def _value(self, column, name, cohort):
        """
        Returns one factor.

        Raises:
            KeyError: if the name cannot be used or has no row for the cohort.
        """
        d = self._usable()
        named = d[d[self.name_column] == name]
        rows = named[named["cohort"] == cohort]
        if rows.empty:
            rows = named[named["cohort"] == "all"]
        if len(rows) != 1:
            raise KeyError(f"no single {column} for {self.name_column} '{name}', cohort '{cohort}'; "
                           f"names that can be used: {', '.join(self.get_names())}")
        return float(rows[column].iloc[0])

    def get_names(self):
        """
        Returns the names that can be used in the input file.
        """
        return list(self._usable()[self.name_column].unique())

    def get_data(self):
        """
        Returns the DataFrame of factors.
        """
        return self.data_frame


class ManureStorageN2OFactors(FactorsByCohort):
    """
    Direct N2O from stored manure (EF3, kg N2O-N per kg N excreted into the store): one row per manure store and
    cohort. IPCC 2019 Refinement, Vol 4 Ch 10, Table 10.21, and cattle_nid_default, derived from NID 2026.
    """

    def _usable(self):
        return self.data_frame[self.data_frame["is_selectable"] == 1]

    def get_factor(self, mm_storage, cohort):
        """
        Returns the factor of a manure store for a cohort.
        """
        return self._value("ef_n2o_direct_storage", mm_storage, cohort)

    def get_stores(self):
        """
        Returns the manure stores that can be named in the input column mm_storage.
        """
        return self.get_names()


class ManureStorageNH3Factors(FactorsByCohort):
    """
    Ammonia lost in the house and in the store (kg NH3-N per kg ammoniacal N): one row per manure store and cohort.
    Ireland Informative Inventory Report 2026, section 5.2.1 and Annex E.
    """

    def get_housing_factor(self, mm_storage, cohort):
        """
        Returns the share of the ammoniacal N excreted in the house that is lost there as NH3.
        """
        return self._value("ef_nh3_housing", mm_storage, cohort)

    def get_storage_factor(self, mm_storage, cohort):
        """
        Returns the share of the ammoniacal N entering the store that is lost there as NH3.
        """
        return self._value("ef_nh3_storage", mm_storage, cohort)

    def get_stores(self):
        """
        Returns the manure stores that can be named in the input column mm_storage.
        """
        return self.get_names()


class ManureSpreadingNH3Factors(FactorsByCohort):
    """
    Ammonia lost when manure is spread (kg NH3-N per kg ammoniacal N): one row per spreading method and cohort.
    Ireland Informative Inventory Report 2026, section 5.2.1 and Annex E.
    """

    name_column = "daily_spreading"

    def get_factor(self, daily_spreading, cohort):
        """
        Returns the factor of a spreading method for a cohort.
        """
        return self._value("ef_nh3_spreading", daily_spreading, cohort)


class ManureStoreNames(object):
    """
    Names of manure stores used before 0.4.0 and the names that replace them.

    Args:
        data (pd.DataFrame): The manure_store_names table.
    """

    def __init__(self, data):
        self.new_names = dict(zip(data["old_name"], data["new_name"]))

    def get_current_name(self, mm_storage):
        """
        Returns the current name of a store. An old name gives a DeprecationWarning; any other name is returned as it is.
        """
        if mm_storage not in self.new_names:
            return mm_storage
        new = self.new_names[mm_storage]
        warnings.warn(f"mm_storage '{mm_storage}' is deprecated since cattle_lca 0.4.0; use '{new}'",
                      DeprecationWarning, stacklevel=3)
        return new


class FeedNutrition(object):
    """
    Feeds used in Ireland (Teagasc, Nutritional Characteristics of Feed Ingredients for Ruminants): protein, energy and
    fibre on a dry matter basis, one row per feed.

    Args:
        data (pd.DataFrame): The feed_nutrition table, one country.
    """

    def __init__(self, data):
        self.data_frame = data

    def get_silages(self):
        """
        Returns the silages that can be named in the input column silage.
        """
        d = self.data_frame
        return list(d[d["is_silage"] == 1]["feed"])

    def get_default_silage(self):
        """
        Returns the silage used when the input column silage is missing or blank.
        """
        d = self.data_frame
        return d[d["is_default_silage"] == 1]["feed"].iloc[0]

    def get_silage_crude_protein(self, silage):
        """
        Returns the crude protein of a silage, % of dry matter.

        Raises:
            KeyError: if it is not one of the silages of the table.
        """
        if silage not in self.get_silages():
            raise KeyError(f"no silage '{silage}'; names that can be used: {', '.join(self.get_silages())}")
        return self._crude_protein(silage)

    def get_grazed_crude_protein(self, forage):
        """
        Returns the crude protein (% of dry matter) of the feed grazed as a forage type, or None when the table has no
        feed for that type.
        """
        d = self.data_frame
        feeds = d[d["grazed_as_forage"] == forage]["feed"]
        return None if feeds.empty else self._crude_protein(feeds.iloc[0])

    def _crude_protein(self, feed):
        d = self.data_frame
        return float(d[d["feed"] == feed]["crude_protein"].iloc[0])

    def get_data(self):
        """
        Returns the DataFrame of feeds.
        """
        return self.data_frame


class ConcentrateByCohort(object):
    """
    The concentrate each cattle cohort eats when its input con_type is 'concentrate': dairy or beef, with its crude
    protein on a dry matter basis, one row per cohort.

    Args:
        data (pd.DataFrame): The concentrate_by_cohort table, one country.
    """

    def __init__(self, data):
        self.data_frame = data

    def get_crude_protein(self, cohort):
        """
        Returns the crude protein (% of dry matter) of the concentrate of a cohort, or None when the table has no row
        for it.
        """
        d = self.data_frame
        rows = d[d["cohort"] == cohort]["crude_protein"]
        return None if rows.empty else float(rows.iloc[0])

    def get_data(self):
        """
        Returns the DataFrame of cohorts.
        """
        return self.data_frame


class PExcretionByCohort(object):
    """
    Phosphorus excreted per head per year by cattle cohort (elemental P), from the Nitrates Regulations, Schedule 2
    Table 6 (S.I. 42/2025). Dairy cows have one row per milk band.

    Args:
        data (pd.DataFrame): The p_excretion_by_cohort table, one country.
    """

    def __init__(self, data):
        self.data_frame = data

    def get_p_excreted(self, cohort, milk_kg_per_year=None):
        """
        Returns kg P excreted per head per year. For a cohort with milk bands, the band of milk_kg_per_year; on a
        boundary (4,500 or 6,500 kg) the band with both limits applies, as in the statute.

        Raises:
            KeyError: if the table has no row for the cohort, or no band for the milk yield.
        """
        d = self.data_frame
        rows = d[d["cohort"] == cohort]
        if rows.empty:
            raise KeyError(f"no P excretion rate for cohort '{cohort}'")
        if len(rows) == 1:
            return float(rows["p_excreted"].iloc[0])
        low, high = rows["milk_yield_min"], rows["milk_yield_max"]
        match = rows[(low.isna() | (milk_kg_per_year >= low)) & (high.isna() | (milk_kg_per_year <= high))]
        if match.empty:
            raise KeyError(f"no P excretion band for cohort '{cohort}' at {milk_kg_per_year} kg milk a year")
        closed = match[match["milk_yield_min"].notna() & match["milk_yield_max"].notna()]
        return float((closed if not closed.empty else match)["p_excreted"].iloc[0])

    def get_data(self):
        """
        Returns the DataFrame of rates.
        """
        return self.data_frame


class VolatileSolidsFeeds(object):
    """
    The feeds used for volatile solids (O'Mara 2006): gross energy (MJ per kg dry matter), organic matter content and
    organic matter digestibility (fractions), one row per feed and animal group.

    Args:
        data (pd.DataFrame): The volatile_solids_feeds table, one country.
    """

    def __init__(self, data):
        self.data_frame = data

    def get_feed(self, feed, animal_group):
        """
        Returns (gross energy, organic matter, organic matter digestibility) of a feed ("silage", "concentrate" or
        "grass") for an animal group ("dairy_cows", "suckler_cows" or "other_cattle").

        Raises:
            KeyError: if the table has no such feed.
        """
        d = self.data_frame
        rows = d[(d["feed"] == feed) & (d["animal_group"] == animal_group)]
        if len(rows) != 1:
            raise KeyError(f"no single feed for {feed}, {animal_group}")
        row = rows.iloc[0]
        return (float(row["gross_energy"]), float(row["organic_matter"]), float(row["organic_matter_digestibility"]))

    def get_data(self):
        """
        Returns the DataFrame of feeds.
        """
        return self.data_frame

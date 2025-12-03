import pathlib
import os
import logging
import pandas as pd


from mobility.transport_costs.path_travel_costs import PathTravelCosts
from mobility.transport_modes.carpool.simple.simple_carpool_parameters import SimpleCarpoolParameters
from mobility.file_asset import FileAsset

class SimpleCarpoolTravelCosts(FileAsset):
    """
    A class for computing carpooling travel distance and time (OD matrix) 
    using car travel costs, inheriting from FileAsset.
    
    Only distance and time are stored in the Parquet, to match the car travel costs structure.
    """

    def __init__(self, car_travel_costs: PathTravelCosts, parameters: SimpleCarpoolParameters):
        inputs = {
            "car_travel_costs": car_travel_costs,
            "parameters": parameters
        }

        self.transport_zones = car_travel_costs.inputs["transport_zones"]
        file_name = f"simplified_carpool{parameters.number_persons}_travel_costs.parquet"
        cache_path = pathlib.Path(os.environ["MOBILITY_PROJECT_DATA_FOLDER"]) / file_name

        super().__init__(inputs, cache_path)

    def get_cached_asset(self, *args, **kwargs) -> pd.DataFrame:
        logging.info("Travel costs already prepared. Reusing the file: " + str(self.cache_path))
        costs = pd.read_parquet(self.cache_path)
        return costs

    def create_and_get_asset(self, *args, **kwargs) -> pd.DataFrame:
        logging.info(f"Preparing carpool travel costs for {self.inputs['parameters'].number_persons} occupants...")
        costs = self.compute_travel_costs()
        costs.to_parquet(self.cache_path)
        return costs

    def compute_travel_costs(self) -> pd.DataFrame:
        """
        Computes carpool travel distance and time, including return trips.
        Returns a DataFrame with columns: from, to, distance, time, mode
        """
        costs = self.inputs["car_travel_costs"].get()[["from", "to", "distance", "time"]]
        params = self.inputs["parameters"]

        # Adjust time and distance for additional passengers
        costs["time"] += (params.number_persons - 1) * (
            params.relative_delay_per_passenger * costs["time"] + params.absolute_delay_per_passenger / 60
        )
        costs["distance"] += (params.number_persons - 1) * (
            params.relative_extra_distance_per_passenger * costs["distance"] + params.absolute_extra_distance_per_passenger
        )

        # Add mode
        costs["mode"] = "carpool"

        # Create return trips
        ret_costs = costs.copy()
        ret_costs["mode"] = "carpool_return"
        ret_costs["ret_from"] = ret_costs["to"]
        ret_costs["ret_to"] = ret_costs["from"]
        ret_costs.drop(["from", "to"], axis=1, inplace=True)
        ret_costs.rename({"ret_from": "from", "ret_to": "to"}, axis=1, inplace=True)

        # Combine forward and return trips
        costs = pd.concat([costs, ret_costs], ignore_index=True)

        return costs

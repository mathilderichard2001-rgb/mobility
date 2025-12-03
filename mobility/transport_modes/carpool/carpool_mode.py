from typing import List

from mobility.transport_modes.transport_mode import TransportMode
from mobility.transport_modes.car import CarMode
from mobility.transport_modes.carpool.detailed import DetailedCarpoolRoutingParameters, DetailedCarpoolGeneralizedCostParameters, DetailedCarpoolTravelCosts, DetailedCarpoolGeneralizedCost
from mobility.transport_modes.modal_transfer import IntermodalTransfer
from mobility.generalized_cost_parameters import GeneralizedCostParameters
from mobility.cost_of_time_parameters import CostOfTimeParameters
from mobility.transport_costs.path_generalized_cost import PathGeneralizedCost

from mobility.transport_modes.carpool.simple import SimpleCarpoolParameters, SimpleCarpoolTravelCosts

# class CarpoolMode(TransportMode):
    
#     def __init__(
#         self,
#         car_mode: CarMode,
#         routing_parameters: DetailedCarpoolRoutingParameters = None,
#         generalized_cost_parameters: DetailedCarpoolGeneralizedCostParameters = None,
#         intermodal_transfer: IntermodalTransfer = None,
#         survey_ids: List[str] = [],
#         ghg_intensity: float = 0.109
#     ):
            
#         routing_parameters = routing_parameters or DetailedCarpoolRoutingParameters()
#         travel_costs = DetailedCarpoolTravelCosts(car_mode.travel_costs, routing_parameters, intermodal_transfer)
        
#         congestion = car_mode.congestion
        
#         generalized_cost_parameters = generalized_cost_parameters or DetailedCarpoolGeneralizedCostParameters()
#         generalized_cost = DetailedCarpoolGeneralizedCost(travel_costs, generalized_cost_parameters)
            
#         super().__init__(
#             "carpool",
#             travel_costs,
#             generalized_cost,
#             congestion=congestion,
#             ghg_intensity=ghg_intensity,
#             vehicle=car_mode.vehicle,
#             multimodal=True,
#             return_mode="carpool_return",
#             survey_ids=survey_ids
#         )
        
#essai simple
        
class CarpoolMode(TransportMode):
    
    def __init__(
        self,
        car_mode: CarMode,
        routing_parameters: SimpleCarpoolParameters = None, #appeler avec arguments ?
        generalized_cost_parameters: GeneralizedCostParameters = None,
        #generalized_cost_parameters: DetailedCarpoolGeneralizedCostParameters = None,
         
        
        intermodal_transfer: IntermodalTransfer = None,
        survey_ids: List[str] = [],
        ghg_intensity: float = 0.109
    ):

        mode_name = "carpool"
        routing_parameters = SimpleCarpoolParameters()
        
        travel_costs = SimpleCarpoolTravelCosts(car_mode.travel_costs, routing_parameters)

        congestion = car_mode.congestion
        
        if generalized_cost_parameters is None:
            generalized_cost_parameters = GeneralizedCostParameters(
                cost_constant=0.0,
                cost_of_distance=0.1,
                cost_of_time=CostOfTimeParameters()
            )

        generalized_cost = PathGeneralizedCost(
            travel_costs,
            generalized_cost_parameters,
            mode_name=mode_name
        )
        
        #generalized_cost_parameters = generalized_cost_parameters or DetailedCarpoolGeneralizedCostParameters()
       # generalized_cost = DetailedCarpoolGeneralizedCost(travel_costs, generalized_cost_parameters)
            
        super().__init__(
            "carpool",
            travel_costs,
            generalized_cost, 
            congestion=congestion,
            ghg_intensity=ghg_intensity,
            vehicle=car_mode.vehicle,
            multimodal=True,
            return_mode="carpool_return",
            survey_ids=survey_ids
        )
   
        
        
# from typing import List

# from mobility.transport_zones import TransportZones
# from mobility.transport_costs.path_travel_costs import PathTravelCosts
# from mobility.transport_modes.transport_mode import TransportMode
# from mobility.path_routing_parameters import PathRoutingParameters
# from mobility.generalized_cost_parameters import GeneralizedCostParameters
# from mobility.cost_of_time_parameters import CostOfTimeParameters
# from mobility.transport_costs.path_generalized_cost import PathGeneralizedCost
# from mobility.transport_modes.osm_capacity_parameters import OSMCapacityParameters
# from mobility.transport_graphs.speed_modifier import SpeedModifier

# class CarMode(TransportMode):
#     """
#     A class for car transportation. Creates travel costs for the mode, using the provided parameters or default ones.
    
#     Attributes:
#         transport_zones (TransportZones): transport zones to consider
#         parameters(CarParameters): composants of cost. Default: standard parameters.
#     """
    
#     def __init__(
#         self,
#         transport_zones: TransportZones,
#         routing_parameters: PathRoutingParameters = None,
#         osm_capacity_parameters: OSMCapacityParameters = None,
#         generalized_cost_parameters: GeneralizedCostParameters = None,
#         congestion: bool = False,
#         congestion_flows_scaling_factor: float = 0.1,
#         speed_modifiers: List[SpeedModifier] = [],
#         survey_ids: List[str] = ["3.30", "3.31", "3.32", "3.33", "3.39"],
#         ghg_intensity: float = 0.218
#     ):
        
#         mode_name = "car"
        
#         if routing_parameters is None:
#             routing_parameters = PathRoutingParameters(
#                 filter_max_time=1.0,
#                 filter_max_speed=60.0
#             )
            
#         if osm_capacity_parameters is None:
#             osm_capacity_parameters = OSMCapacityParameters(mode_name)
        
#         if generalized_cost_parameters is None:
#             generalized_cost_parameters = GeneralizedCostParameters(
#                 cost_constant=0.0,
#                 cost_of_distance=0.1,
#                 cost_of_time=CostOfTimeParameters()
#             )
            
        
#         travel_costs = PathTravelCosts(
#             mode_name, 
#             transport_zones, 
#             routing_parameters, 
#             osm_capacity_parameters,
#             congestion,
#             congestion_flows_scaling_factor,
#             speed_modifiers
#         )
        
#         generalized_cost = PathGeneralizedCost(
#             travel_costs,
#             generalized_cost_parameters,
#             mode_name=mode_name
#         )
        
#         super().__init__(
#             mode_name,
#             travel_costs,
#             generalized_cost,
#             congestion=congestion,
#             ghg_intensity=ghg_intensity,
#             vehicle="car",
#             survey_ids=survey_ids
#         )
        
        

        
        

from attrs import define, field
from hopp.simulation.base import BaseClass
from hopp.simulation.technologies.power_source import PowerSource
from hopp.utilities.log import hybrid_logger as logger
from hopp.utilities.validators import gt_zero, contains, range_val
from hopp.simulation.technologies.diesel.diesel_system_model import DieselGenset
from hopp.simulation.technologies.sites import SiteInfo

@define
class DieselConfig(BaseClass):
    system_capacity_kw: float
    system_capacity_hours: float


    electric_losses: float = field(default = 10.0, validator=range_val(0,30.0))
    generator_power_factor: float = field(default = 0.8)
    fuel_type: str = field(default = "diesel", validator=contains(["diesel","biodiesel","lng","methanol","ethanol"]))
    

    system_capacity_kwh: float = field(init = False)
    fuel_tank_capacity_gal: float = field(init = False)
    fuel_efficiency_kWh_pr_gal: float = field(init = False)
    
    def __attrs_post_init__(self):
        self.system_capacity_kwh = self.system_capacity_hours*self.system_capacity_kw
        #https://en.wikipedia.org/wiki/Gasoline_gallon_equivalent#Gasoline_gallon_equivalent_tables
        fuel_efficiency_table_kWh_pr_gal = {
            "diesel": 37.95, 
            "biodiesel": 35.04,
            "lng": 21.98,
            "methanol": 16.65,
            "ethanol": 22.30
        }
        self.fuel_efficiency_kWh_pr_gal = fuel_efficiency_table_kWh_pr_gal[self.fuel_type]
        self.fuel_tank_capacity_gal = self.system_capacity_kwh/self.fuel_efficiency_kWh_pr_gal

        pass

@define
class DieselPlant(PowerSource):
    site: SiteInfo
    config: DieselConfig
    config_name: str = field(init=False, default="DieselOwner")

    def __attrs_post_init__(self):

        system_model = DieselGenset(self.config)

        super().__init__("DieselPlant", self.site, system_model, financial_model)
        # creates self._system_model, self._layout and self._dispatch
        self._dispatch = None
        self.site = None

    def simulate_power(self):
        pass
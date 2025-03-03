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
    system_capacity_kwh: float
    
    def __attrs_post_init__(self):
        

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
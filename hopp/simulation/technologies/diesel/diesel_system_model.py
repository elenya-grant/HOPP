from attrs import define, field
from typing import TYPE_CHECKING
from hopp.simulation.base import BaseClass
if TYPE_CHECKING:
    from hopp.simulation.technologies.diesel.draft import DieselConfig

@define
class DieselGenset(BaseClass):

    config: "DieselConfig" = field()

    system_capacity: float = field(init = False)

    gen: list[float] = field(init = False)
    annual_energy: float = field(init = False)
    capacity_factor: float = field(init = False)
    annual_energy_pre_curtailment_ac: float = field(init = False)
    
    def __attrs_post_init__(self):
        pass

    def value(self, name: str, set_value = None):
        if set_value is not None:
            self.__setattr__(name, set_value)
        else:
            return self.__getattribute__(name)

    def execute(self):
        self.gen
        self.annual_energy
        self.capacity_factor
        self.annual_energy_pre_curtailment_ac
        
    def export(self):
        config = {
            'system_capacity': self.system_capacity,
            'annual_energy': self.annual_energy,
        }
        return config
        
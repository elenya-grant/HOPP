import os
import pandas as pd
from attrs import define, field
from typing import TYPE_CHECKING
from hopp.simulation.base import BaseClass
if TYPE_CHECKING:
    from hopp.simulation.technologies.diesel.diesel_plant import DieselConfig

@define
class DieselGenset(BaseClass):

    config: "DieselConfig" = field()

    system_capacity: float = field(init = False)

    gen: list[float] = field(init = False)
    annual_energy: float = field(init = False)
    capacity_factor: float = field(init = False)
    annual_energy_pre_curtailment_ac: float = field(init = False)
    annual_fuel_consumption_gal: float = field(init = False)
    
    fuel_consumption_gal: list[float] = field(init = False)
    
    
    def __attrs_post_init__(self):
        pass
    
    def initialize_fuel_consumption_curve(self):
        fpath = os.path.join(os.path.dirname(__file__),"approximate_diesel_fuel_consumption_chart.csv")
        fpath = os.path.join(os.path.dirname(__file__),"diesel_fuel_consumption_per_kVA.csv")
        df = pd.read_csv(fpath)
        if self.config.system_capacity_kw>df["Generator Size (kW)"].max():
            self.config.system_capacity_kw%df["Generator Size (kW)"]
            even_num_generators = len(df[self.config.system_capacity_kw%df["Generator Size (kW)"]==0])>0
            if even_num_generators:
                i_option = df[self.config.system_capacity_kw%df["Generator Size (kW)"]==0].index.to_list()
                i_use = (self.config.system_capacity_kw//df.loc[i_option])["Generator Size (kW)"].idxmin()
                n_generators = self.config.system_capacity_kw//df.loc[i_use]["Generator Size (kW)"]
                generator_capacity_kW = df.loc[i_use]["Generator Size (kW)"]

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
        
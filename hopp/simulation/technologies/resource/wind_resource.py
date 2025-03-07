import csv, os
from pathlib import Path
from typing import Union, Optional, List
from PySAM.ResourceTools import SRW_to_wind_data
from scipy.constants import atmosphere
import urllib.parse
import pandas as pd
from hopp.utilities.keys import get_developer_nrel_gov_key, get_developer_nrel_gov_email
from hopp.simulation.technologies.resource.resource import Resource
from hopp import ROOT_DIR

#https://wrdb.nrel.gov
BCHRR_BASE_URL = "https://developer.nrel.gov/api/wind-toolkit/v2/wind/wtk-bchrrr-v1-0-0-download.csv?"
WTK_BASE_URL = "https://developer.nrel.gov/api/wind-toolkit/v2/wind/wtk-srw-download"
TAP_BASE_URL = "https://dw-tap.nrel.gov/v2/srw" #https://github.com/NREL/dw-tap-api/blob/master/docs/datasets_and_analysis.md#era5


class WindResource(Resource):
    """ Class to manage Wind Resource data from API calls or preloaded data.
    """

    allowed_hub_height_meters: List[int] = [10, 40, 60, 80, 100, 120, 140, 160, 200]
    
    #: the hub-height for wind resource data (meters)
    hub_height_meters: float
    # TODO: if optimizer will modify hub height, need to download a range rather than a single
    
    #: dictionary of heights and filenames to download from Wind Toolkit
    file_resource_heights: dict


    def __init__(
        self, 
        lat: float, 
        lon: float, 
        year: int, 
        wind_turbine_hub_ht: float, 
        path_resource: Union[str, Path] = ROOT_DIR / "simulation" / "resource_files", 
        filepath: Union[str, Path] ="", 
        source: str = "WTK", 
        use_api: bool = False,
        resource_data: Optional[dict] = None,
        **kwargs
    ):
        """Resource class to download wind resource data using API call or set with preloaded dictionary

        Args:
            lat (float): latitude corresponding to location for wind resource data
            lon (float): longitude corresponding to location for wind resource data
            year (int): year for resource data. must be between 2007 and 2014
            wind_turbine_hub_ht (float): turbine hub height (m)
            path_resource (Union[str, Path], optional): filepath to resource_files directory. Defaults to ROOT_DIR/"simulation"/"resource_files".
            filepath (Union[str, Path], optional): file path of resource file to load
            source (str): Which API to use. Options are TAP and WIND Toolkit (WTK).
            use_api (bool, optional): Make an API call even if there's an existing file. Defaults to False.
            resource_data (Optional[dict], optional): dictionary of preloaded and formatted wind resource data. Defaults to None.
            kwargs: extra kwargs
        """
        super().__init__(lat, lon, year)   

        # if resource_data is input as a dictionary then set_data   
        if isinstance(resource_data,dict):
            self.data = resource_data
            self.hub_height_meters = wind_turbine_hub_ht
            return 
        
        # if resource_data is not provided, download or load resource data
        if isinstance(path_resource,str):
            path_resource = Path(path_resource).resolve()
        if os.path.isdir(path_resource):
            self.path_resource = path_resource
        if path_resource.parts[-1]!="wind":
            self.path_resource = self.path_resource / 'wind'

        self.file_resource_heights = None
        self.update_height(wind_turbine_hub_ht)
        self.source = source

        if filepath == "":
            self.filename = ""
            self.calculate_heights_to_download()
        else:
            self.filename = filepath

        self.check_download_dir()

        if not os.path.isfile(self.filename) or use_api:
            self.download_resource()
        
        self.format_data()
        
    def calculate_heights_to_download(self):
        """
        Given the system hub height, and the available hubheights from WindToolkit,
        determine which heights to download to bracket the hub height
        """
        hub_height_meters = self.hub_height_meters

        # evaluate hub height, determine what heights to download
        heights = [hub_height_meters]
        if hub_height_meters not in self.allowed_hub_height_meters:
            height_low = self.allowed_hub_height_meters[0]
            height_high = self.allowed_hub_height_meters[-1]
            for h in self.allowed_hub_height_meters:
                if h < hub_height_meters:
                    height_low = h
                elif h > hub_height_meters:
                    height_high = h
                    break
            heights[0] = height_low
            heights.append(height_high)

        filename_base = f"{self.latitude}_{self.longitude}_windtoolkit_{self.year}_{self.interval}min"
        file_resource_full = filename_base
        file_resource_heights = dict()

        for h in heights:
            h_int = int(h)
            file_resource_heights[h_int] = self.path_resource/(filename_base + f'_{h_int}m.srw')
            file_resource_full += f'_{h_int}m'
        file_resource_full += ".srw"

        self.file_resource_heights = file_resource_heights
        self.filename = self.path_resource / file_resource_full

    def update_height(self, hub_height_meters):
        self.hub_height_meters = hub_height_meters
        self.calculate_heights_to_download()

    def download_resource(self):
        success = False

        if self.source == "WTK":
            for height, f in self.file_resource_heights.items():
                url = '{base}?year={year}&lat={lat}&lon={lon}&hubheight={hubheight}&api_key={api_key}&email={email}'.format(
                    base=WTK_BASE_URL, year=self.year, lat=self.latitude, lon=self.longitude, hubheight=height, api_key=get_developer_nrel_gov_key(), email=get_developer_nrel_gov_email()
                )
                success = self.call_api(url, filename=f)

            
        elif self.source == "HRR":
            wind_attributes = ["pressure_0m"]
            heights = [h for h in self.file_resource_heights.keys()]
            attribute_desc = ["windspeed","temperature","winddirection"]
            
            for hh in heights:
                wind_attributes += [f"{a}_{hh}m" for a in attribute_desc]
                
            attributes = ",".join(a for a in wind_attributes)

            input_data = {
                "api_key": get_developer_nrel_gov_key(),
                "email": get_developer_nrel_gov_email(),
                "names": [str(self.year)],
                "interval": self.interval,
                "leap_day": str(self.leap_year),
                "utc": str(self.utc),
                "attributes": attributes,
                "wkt": f"POINT({self.longitude} {self.latitude})"
                }
            self.filename = self.filename.replace(".srw",".csv")
            url = BCHRR_BASE_URL + urllib.parse.urlencode(input_data, True)
            success = self.call_api(url, filename=self.filename)
            []
        elif self.source == "TAP":
            url = '{base}?height={hubheight}m&lat={lat}&lon={lon}&year={year}'.format(
                base=TAP_BASE_URL, year=self.year, lat=self.latitude, lon=self.longitude, hubheight=height
            )
            msg = (
                "WindWatts (previously named TAP) is not currently an option "
                "for wind resource data downloads. Please try setting ``source`` to "
                "either 'WTK' (resource years 2007-2014) or 'HRR' (resource years 2015-2023)"
                )
            raise NotImplementedError(msg)
            
        if not success:
            raise ValueError('Unable to download wind data')

        # combine into one file to pass to SAM
        if self.source == "WTK":
            if len(list(self.file_resource_heights.keys())) > 1:
                success = self.combine_wind_files()

                if not success:
                    raise ValueError('Could not combine wind resource files successfully')
        return success

    def combine_wind_files(self):
        """
        Parameters
        ---------
        file_resource_heights: dict
            Keys are height in meters, values are corresponding files
            example {40: path_to_file, 60: path_to_file2}
        file_out: string
            File path to write combined srw file
        """
        data = [None] * 2
        for height, f in self.file_resource_heights.items():
            if os.path.isfile(f):
                with open(f) as file_in:
                    csv_reader = csv.reader(file_in, delimiter=',')
                    line = 0
                    for row in csv_reader:
                        if line < 2:
                            data[line] = row
                        else:
                            if line >= len(data):
                                data.append(row)
                            else:
                                data[line] += row
                        line += 1

        with open(self.filename, 'w', newline='') as fo:
            writer = csv.writer(fo)
            writer.writerows(data)

        return os.path.isfile(self.filename)

    def format_data(self):
        """
        Format as 'wind_resource_data' dictionary for use in PySAM.
        """
        if not os.path.isfile(self.filename):
            raise FileNotFoundError(f"{self.filename} does not exist. Try `download_resource` first.")

        self.data = self.filename
    
    def csv_to_wind_data(self,filename):
        # TODO: complete this function
        #https://sam.nrel.gov/images/web_page_files/sam-help-2020-2-29-r2_weather_file_formats.pdf
        data_types = ['temperature', 'pressure', 'speed', 'direction']
        data_units = ['C','atm','m/s','Degrees']

        wind_data = pd.read_csv(filename,header=2)
        meta_data = pd.read_csv(filename,nrows=1)
        data_columns = [k for k in  wind_data.columns.to_list() if "Wind" in k or "Air" in k]
        data_desc = [k.split(" at ")[0].strip() for k in data_columns if " at " in k]
        heights = [int(k.split(" at ")[-1].split("m")[0]) for k in data_columns if " at " in k.lower()]
        data_names = [k.lower().replace("wind","").replace("air","").strip() for k in data_desc]
        
        if not any('pressure' in k for k in data_names):
            pressure_col = [k for k in data_columns if "pressure" in k.lower()][0]
            pressure_units = pressure_col.split("(")[-1].split(")")[0]
            if pressure_units.lower() ==  "pa":
                wind_data["pressure"] = wind_data[pressure_col]/atmosphere
            elif pressure_units.lower() == "atm":
                wind_data = wind_data.rename(columns = {pressure_col:"pressure"})

    @Resource.data.setter
    def data(self, data_info):
        """
        Sets the wind resource data to a dictionary in SAM Wind format (see Pysam.ResourceTools.SRW_to_wind_data)
        """
        if isinstance(data_info,dict):
            self._data = data_info
        else:
            if ".srw" in data_info:
                #assumes time zone is in utc and row 1 is hour ending at 1am
                self._data = SRW_to_wind_data(data_info)
            if ".csv" in data_info:
                self._data = self.csv_to_wind_data(data_info)
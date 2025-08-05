import os
import pytest
import numpy as np
from pytest import fixture, approx
from hopp.simulation.technologies.resource.wind_resource_types import (
    WTKSRW,
    BCHRRR,
    WTKLEDAlaska,
    WTKLEDConus,
    NOW23
)
from hopp.simulation.technologies.resource.wind_resource_manager import WindResource
# from hopp.simulation.technologies.resource.alaska_wind import AlaskaWindData

from hopp.utilities.keys import set_nrel_key_dot_env
from hopp import ROOT_DIR

path_resource = os.path.join(ROOT_DIR,"simulation","resource_files")

@fixture
def ak_wind_info():
    return {"lat": 66.68, "lon":-162.5, "year":2019, "height":90}

@fixture
def conus_wind_info():
    return {"lat":35.2018863,"lon":-101.945027,"height":90}

@fixture
def ca_wind_info():
    return {"lat":38.08567084703964,"lon":-127.29943684071108,"height":90}

def test_wtk_led_alaska_from_file(ak_wind_info, subtests):
    dataset = 'WTK_LED_Alaska'

    ak_data = WTKLEDAlaska(ak_wind_info["height"],ak_wind_info["lat"],ak_wind_info["lon"],ak_wind_info["year"],data_source = 'API',path_resource=path_resource)
    with subtests.test("WTK LED Alaska: from file"):
        assert all(k in ['heights','data','fields'] for k in list(ak_data._data.keys()))

    data = WindResource(
        ak_wind_info["height"],
        ak_wind_info["lat"],
        ak_wind_info["lon"],
        ak_wind_info["year"],
        dataset,
        data_source = 'API',
        path_resource=path_resource
    )

    with subtests.test("WTK LED Alaska: from file using WindResourceManager"):
        assert all(k in ['heights','data','fields'] for k in list(data._data.keys()))
    
    with subtests.test("WTK LED Alaska: Data shape"):
        assert np.array(data._data['data']).shape == (8760,7)
        

def test_BC_HRRR_from_file(conus_wind_info,subtests):
    year = 2015
    dataset = 'BC_HRRR'
    bchrr_data = BCHRRR(conus_wind_info["height"],conus_wind_info["lat"],conus_wind_info["lon"],year,data_source = 'API',path_resource=path_resource)
    
    with subtests.test("BCHRR: from file"):
        assert all(k in ['heights','data','fields'] for k in list(bchrr_data._data.keys()))

    data = WindResource(
        conus_wind_info["height"],
        conus_wind_info["lat"],
        conus_wind_info["lon"], 
        year,
        dataset,
        data_source='API',
        path_resource=path_resource
    )

    with subtests.test("BCHRR: from file using WindResourceManager"):
        assert all(k in ['heights','data','fields'] for k in list(data._data.keys()))
    
    with subtests.test("BCHRR: Data shape"):
        assert np.array(data._data['data']).shape == (8760,8)

def test_windtoolkit_from_file(conus_wind_info,subtests):
    year = 2012
    dataset = 'windtoolkit'
    wtk_data = WTKSRW(conus_wind_info["height"],conus_wind_info["lat"],conus_wind_info["lon"],year,data_source = 'API',path_resource=path_resource)
    
    with subtests.test("windtoolkit: from file"):
        assert all(k in ['heights','data','fields'] for k in list(wtk_data._data.keys()))

    data = WindResource(
        conus_wind_info["height"],
        conus_wind_info["lat"],
        conus_wind_info["lon"], 
        year,
        dataset,
        data_source='API',
        path_resource=path_resource
    )
    with subtests.test("windtoolkit: from file using WindResourceManager"):
        assert all(k in ['heights','data','fields'] for k in list(data._data.keys()))
    
    with subtests.test("windtoolkit: Data shape"):
        assert np.array(data._data['data']).shape == (8760,8)

def test_wtk_led_conus_from_file(conus_wind_info, subtests):
    year = 2019
    dataset = 'WTK_LED_CONUS'
    wtk_led_data = WTKLEDConus(conus_wind_info["height"],conus_wind_info["lat"],conus_wind_info["lon"],year,data_source = 'API',path_resource=path_resource)
    
    with subtests.test("WTK LED CONUS: from file"):
        assert all(k in ['heights','data','fields'] for k in list(wtk_led_data._data.keys()))

    data = WindResource(
        conus_wind_info["height"],
        conus_wind_info["lat"],
        conus_wind_info["lon"], 
        year,
        dataset,
        data_source='API',
        path_resource=path_resource
    )
    with subtests.test("WTK LED CONUS: from file using WindResourceManager"):
        assert all(k in ['heights','data','fields'] for k in list(data._data.keys()))
    
    with subtests.test("WTK LED CONUS: Data shape"):
        assert np.array(data._data['data']).shape == (8760,7)

def test_NOW23_ca_from_file(ca_wind_info, subtests):
    year = 2019
    dataset = 'offshore' #'NOW23'
    region = 'ca'
    now23_data = NOW23(ca_wind_info["height"],ca_wind_info["lat"],ca_wind_info["lon"],year,region,data_source = 'API',path_resource=path_resource)

    with subtests.test("NOW23: from file"):
        assert all(k in ['heights','data','fields'] for k in list(now23_data._data.keys()))

    data = WindResource(
        ca_wind_info["height"],
        ca_wind_info["lat"],
        ca_wind_info["lon"],
        year,
        dataset,
        offshore_location = region,
        data_source='API',
        path_resource=path_resource,
    )
    with subtests.test("NOW23: from file using WindResourceManager"):
        assert all(k in ['heights','data','fields'] for k in list(data._data.keys()))
    
    with subtests.test("NOW23: Data shape"):
        assert np.array(data._data['data']).shape == (8760,7)

# def sub_checks_API():
#     lat = 35.2018863
#     lon = -101.945027
#     year = 2012
#     hub_height = 90
#     wind_resource_filename = ''
#     wind_resource_data = {}
#     data_hub_heights = [60,100]
#     basic_usage = WTKSRW(hub_height,lat,lon,year, data_source = 'API')
#     provided_data = WTKSRW(hub_height,lat,lon,year, resource_data = wind_resource_data, data_source = 'API')
#     provided_filename = WTKSRW(hub_height,lat,lon,year, filename = wind_resource_filename, data_source = 'API')
#     dont_pull_on_init = WTKSRW(hub_height,lat,lon,year, pull_on_init=False, data_source = 'API')
#     provided_heights = WTKSRW(hub_height,lat,lon,year,data_hub_heights, data_source = 'API')



import pytest
from pytest import approx
from numpy.testing import assert_array_almost_equal, assert_allclose
import numpy as np

from hopp.simulation.technologies.wind.wind_plant import WindPlant, WindConfig
from hopp.simulation.technologies.sites.site_info import SiteInfo
from hopp import ROOT_DIR

DEFAULT_SOLAR_RESOURCE_FILE = ROOT_DIR / "simulation"  / "resource_files" / "solar" / "35.2018863_-101.945027_psmv3_60_2012.csv"
DEFAULT_WIND_RESOURCE_FILE = ROOT_DIR / "simulation"  / "resource_files" / "wind" / "35.2018863_-101.945027_windtoolkit_2012_60min_80m_100m.srw"

@pytest.fixture
def site_details():
    site_input = {
        "data": {
            "lat": 35.2018863,
            "lon": -101.945027,
            "year": 2012,
            "site_details": {
                "site_shape": "square",
                "site_area_km2": 1.0,
            },
        },
        "hub_height": 97.0,
        "solar_resource_file": DEFAULT_SOLAR_RESOURCE_FILE,
        "wind_resource_file": DEFAULT_WIND_RESOURCE_FILE,
    }
    return site_input
    

# def test_wind_boundarygrid_layout(site_input):
#     # tests "boundarygrid" wind layout
#     layout_mode = "boundarygrid"

#     site = SiteInfo.from_dict(site_input)
    
#     layout_params = {
#         "min_spacing_D": 3.0,
#         "max_spacing_D": 15.0,
#     }
    
#     wind_input = {
#         'num_turbines': 5,
#         'rotor_diameter': 100.0,
#         'turbine_rating_kw': 2000,
#         'layout_mode': layout_mode,
#         'layout_params': layout_params,
#     }
#     config = WindConfig.from_dict(wind_input)
#     wind_model = WindPlant(site, config=config)
#     xcoords, ycoords = wind_model._layout.turb_pos_x, wind_model._layout.turb_pos_y

#     # expected_xcoords = [1498, 867, 525, 3, 658]
#     # expected_ycoords = [951, 265, 74, 288, 647]

#     # assert_allclose(xcoords,expected_xcoords,atol = 1.0,err_msg="x-coordinate failure")
#     # assert_allclose(ycoords,expected_ycoords,atol = 1.0,err_msg="y-coordinate failure")


def test_wind_basicgrid_layout(site_input, subtests):
    # tests "basicgrid" wind layout
    layout_mode = "basicgrid"

    site = SiteInfo.from_dict(site_input)
    
    layout_params = {
        "row_D_spacing": 5.0,
        "turbine_D_spacing": 5.0,
    }
    
    wind_input = {
        'num_turbines': 16,
        'rotor_diameter': 100.0,
        'turbine_rating_kw': 2000,
        'layout_mode': layout_mode,
        'layout_params': layout_params,
    }
    
    config = WindConfig.from_dict(wind_input)
    wind_model = WindPlant(site, config=config)
    xcoords, ycoords = wind_model._layout.turb_pos_x, wind_model._layout.turb_pos_y
    
    xcoords_unique = np.unique(xcoords)
    ycoords_unique = np.unique(ycoords)

    expected_unique_xcoords = []
    expected_unique_ycoords = []
    with subtests.test("number x-coordinates"):
        assert len(xcoords) == wind_input["num_turbines"]
    with subtests.test("number y-coordinates"):
        assert len(ycoords) == len(xcoords)
    with subtests.test("x coordinates"):
        assert_allclose(xcoords_unique, expected_unique_xcoords, atol = 1.0)
    with subtests.test("y coordinates"):
        assert_allclose(ycoords_unique, expected_unique_ycoords, atol = 1.0)
    

# def test_wind_grid_layout(site_input):
#     # tests "grid" wind layout
#     layout_mode = "grid"

#     site = SiteInfo.from_dict(site_input)
    
#     layout_params = {
#         "min_spacing_D": 5.0,
#     }
    
#     wind_input = {
#         'num_turbines': 10,
#         'rotor_diameter': 100.0,
#         'turbine_rating_kw': 2000,
#         'layout_mode': layout_mode,
#         'layout_params': layout_params,
#     }
#     config = WindConfig.from_dict(wind_input)
#     wind_model = WindPlant(site, config=config)
#     xcoords, ycoords = wind_model._layout.turb_pos_x, wind_model._layout.turb_pos_y

#     # expected_xcoords = [1498, 867, 525, 3, 658]
#     # expected_ycoords = [951, 265, 74, 288, 647]

#     # assert_allclose(xcoords,expected_xcoords,atol = 1.0,err_msg="x-coordinate failure")
#     # assert_allclose(ycoords,expected_ycoords,atol = 1.0,err_msg="y-coordinate failure")


def test_wind_custom_layout(site_input):
    # tests "custom" wind layout
    layout_mode = "custom"

    site = SiteInfo.from_dict(site_input)
    
    layout_params = {
        "layout_x": [1498, 867, 525, 3, 658],
        "layout_y": [951, 265, 74, 288, 647],
    }
    
    wind_input = {
        'num_turbines': 5,
        'rotor_diameter': 100.0,
        'turbine_rating_kw': 2000,
        'layout_mode': layout_mode,
        'layout_params': layout_params,
    }
    config = WindConfig.from_dict(wind_input)
    wind_model = WindPlant(site, config=config)
    xcoords, ycoords = wind_model._layout.turb_pos_x, wind_model._layout.turb_pos_y

    assert_allclose(xcoords,layout_params["layout_x"],atol = 1.0,err_msg="x-coordinate failure for custom wind layout")
    assert_allclose(ycoords,layout_params["layout_y"],atol = 1.0,err_msg="y-coordinate failure for custom wind layout")
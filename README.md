# HOPP: Hybrid Optimization and Performance Platform

[![PyPI version](https://badge.fury.io/py/hopp.svg)](https://badge.fury.io/py/hopp)
![CI Tests](https://github.com/NREL/HOPP/actions/workflows/ci.yml/badge.svg)
[![image](https://img.shields.io/pypi/pyversions/hopp.svg)](https://pypi.python.org/pypi/hopp)
[![License](https://img.shields.io/badge/License-BSD%203--Clause-blue.svg)](https://opensource.org/licenses/BSD-3-Clause)

As part of NREL's [Hybrid Energy Systems Research](https://www.nrel.gov/wind/hybrid-energy-systems-research.html), this
software assesses optimal designs for the deployment of distributed, commercial, and utility-scale hybrid energy plants, particularly considering wind,
solar and storage.

## Software requirements

- Python version 3.10, and 3.11 only

## Installing from Package Repositories

1. HOPP is available as a PyPi package:

    ```bash
    pip install HOPP
    ```

The functions which download resource data require an NREL API key. Obtain a key from [https://developer.nrel.gov/signup/](https://developer.nrel.gov/signup/) and please refer to [Setting up environment variables](#setting-up-environment-variables) to ensure set environment variables as needed. With this installation method, it is strongly encouraged to [set environment variables with conda](#option-1-recommended-setting-variables-with-conda) to prevent unexpected errors.

## Installing from Source

1. Using Git, navigate to a local target directory and clone repository:

    ```bash
    git clone https://github.com/NREL/HOPP.git
    ```

2. Navigate to `HOPP`

    ```bash
    cd HOPP
    ```

3. Create a new virtual environment and change to it. Using Conda and naming it 'hopp':

    ```bash
    conda create --name hopp python=3.11 -y
    conda activate hopp
    ```

4. Install HOPP and its dependencies:

    ```bash
    conda install -y -c conda-forge coin-or-cbc=2.10.8 glpk
    ```

    Note if you are on Windows, you will have to manually install Cbc: https://github.com/coin-or/Cbc.

    - If you want to just use HOPP:

       ```bash
       pip install .  
       ```

    - If you want to work with the examples:

       ```bash
       pip install ".[examples]"
       ```

    - If you also want development dependencies for running tests and building docs. Note the `-e` flag which installs HOPP in-place so you can edit the HOPP package files:  

       ```bash
       pip install -e ".[develop]"
       ```

5. The functions which download resource data require an NREL API key. Obtain a key from:

    [https://developer.nrel.gov/signup/](https://developer.nrel.gov/signup/)

6. To set up the `NREL_API_KEY` and `NREL_API_EMAIL` required for resource downloads, you can create Environment Variables called `NREL_API_KEY` and `NREL_API_EMAIL`. Please refer to [Setting up environment variables](#setting-up-environment-variables) to see the options for setting these environment variables.

7. Verify setup by running tests:

    ```bash
    pytest tests/hopp
    ```

8. To set up `NREL_API_KEY` for resource downloads, first refer to section 6 and 7 above. But for the `.env` file method,
   the file should go in the working directory of your Python project, e.g. directory from where you run `python`.

## Setting up environment variables

HOPP uses environment variables to access user-specific information, such as the NREL API KEY obtained from Section 5 of [Installing from Source](#installing-from-source). and the corresponding email which are **required** for resource data downloads. These variables are called `NREL_API_KEY` and `NREL_API_EMAIL`. 

There are two optional environment variables that can be set: `RESOURCE_PATH` and `MODEL_LIBRARY_PATH`. `RESOURCE_PATH` specifies the filepath for resource data downloads and defaults to `path/to/HOPP/hopp/simulation/resource_files`. `MODEL_LIBRARY_PATH` may be used to specify the filepath for model resource files and defaults to `path/to/HOPP/hopp/simulation/library`. `RESOURCE_PATH` and `MODEL_LIBRARY_PATH` only *need* to be specified if you want the default folder for these to be different than the default. There are two methods for setting these variables.

1. [Setting with conda](#option-1-recommended-setting-variables-with-conda)
2. [Setting with .env file](#option-2-setting-variables-with-env-file)
- **NOTE**: `path/to/HOPP` can be determined by typing `pwd` in the terminal after Step 2 of [Installing from Source](#installing-from-source)
- **NOTE**: `path/to/HOPP/hopp` can be determined in a Python script by running:
    ```python
    from hopp import ROOT_DIR
    print(str(ROOT_DIR))
    ```
- **NOTE**: the default paths for `RESOURCE_PATH` and `MODEL_LIBRARY_PATH` can be determined in a Python script by typing:
    ```python
    from hopp import HOPP_LIBRARY_PATH, HOPP_RESOURCE_PATH
    print("MODEL_LIBRARY_FILEPATH={}".format(str(HOPP_LIBRARY_PATH)))
    print("RESOURCE_PATH={}".format(str(HOPP_RESOURCE_PATH)))
    ```

### Option 1 (recommended): setting variables with conda
It is highly recommended to set `MODEL_LIBRARY_PATH` and `RESOURCE_PATH` as environment variables if HOPP was installed from PyPi so you can view and modify the files within these folders as needed.

Although `MODEL_LIBRARY_PATH` and `RESOURCE_PATH` are optional, even if you want to use the default library paths, its recommended to set them as the default paths which can be determined by determining `path/to/HOPP/hopp` or `path/to/HOPP` and replacing these parts of the below default filepaths:
- The default `MODEL_LIBRARY_PATH` is `path/to/HOPP/hopp/simulation/library`
- The default `RESOURCE_PATH` is `path/to/HOPP/hopp/simulation/resource_files`

You can [set environment variables with conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html#setting-environment-variables). To do this, ensure that your environment is activated (`conda activate hopp`) and then run the following commands:
```bash
conda env config vars set NREL_API_KEY=api_key

conda env config vars set NREL_API_EMAIL=your_email@email.com

# optional environment variable
conda env config vars set MODEL_LIBRARY_PATH=/path/to/library

# optional environment variable
conda env config vars set RESOURCE_PATH=/path/to/resource

# reactivate environment
conda activate hopp
```

### Option 2: setting variables with .env file
create a file named ".env" in the root directory of this project (ex: `/path/to/HOPP/.env`) and add the following lines to the file (`MODEL_LIBRARY_PATH` and `RESOURCE_PATH` are optional to include):
```bash
NREL_API_KEY=api_key
NREL_API_EMAIL=your.name@email.com
MODEL_LIBRARY_PATH=/path/to/library
RESOURCE_PATH=/path/to/resource
```
Using this method requires adding the following code to any Python scripts that run HOPP and require downloading resource data or exporting model files:
```python
from hopp.utilities.keys import set_nrel_key_dot_env
set_nrel_key_dot_env()
```

## Getting Started

The [Examples](./examples/) contain Jupyter notebooks and sample YAML files for common usage scenarios in HOPP. These are actively maintained and updated to demonstrate HOPP's capabilities. For full details on simulation options and other features, see the [documentation](https://hopp.readthedocs.io/en/latest/).

## Contributing

Interested in improving HOPP? Please see the [Contributor's Guide](docs/CONTRIBUTING.md)
for more information.

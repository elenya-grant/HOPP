import sys
import os
import json
import logging
from datetime import datetime
from pathlib import Path
from attrs import define, field
from typing import Optional, Union

from hopp.utilities.validators import contains
from hopp.type_dec import FromDictMixin
from hopp import ROOT_DIR

@define
class LogParams(FromDictMixin):
    logging_level: str = field(
        default="INFO",
        validator=contains(["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL", "FATAL"]),
        converter=(str.strip, str.upper)
    )

    log_path: Union[str, Path] = field(default = Path.cwd() / "log")
    log_to_console: bool = field(default = False)
    fmode: str = field(default = 'w',validator=contains(['w','a']),converter=(str.strip, str.lower))
    verbose: bool = field(default = True)
    log_format: str = field(default =  '%(name)-12s: %(levelname)-8s %(message)s')
    date_time_format: str = field(default = '%m-%d %H:%M')
    run_suffix: str = field(default =  '_' + datetime.now().isoformat().replace(':', '.'))
    log_filename: Optional[str] = field(default =  None)

    def __attrs_post_init__(self):
        if not self.log_to_console:
            if not os.path.isdir(self.log_path):
                os.mkdir(self.log_path)
            if self.log_filename is None:
                self.log_filename = self.log_path / ("hybrid_systems" + self.run_suffix + ".log")
log_dict = None
hopp_log_params_path_cwd =  str(Path.cwd() / "hopp_log_config.json")
hopp_log_params_path_root =  str(ROOT_DIR / "hopp_log_config.json")
if os.path.isfile(hopp_log_params_path_cwd) and log_dict is None:
    with open(hopp_log_params_path_cwd,"rb") as f:
        log_dict = json.load(f)
if os.path.isfile(hopp_log_params_path_root) and log_dict is None:
    with open(hopp_log_params_path_root,"rb") as f:
        log_dict = json.load(f)
if log_dict is None:
    log_dict = {
        "logging_level":"INFO",
        "verbose": True,
    }

log_params = LogParams.from_dict(log_dict)
logging_level = logging.getLevelName(log_params.logging_level)
formatter = logging.Formatter(log_params.log_format)

if log_params.log_to_console:
    
    logging.basicConfig(level=logging_level,
                        datefmt=log_params.date_time_format,
                        stream=sys.stdout)
    handler = logging.StreamHandler()
    handler.setFormatter(formatter)
    if log_params.verbose:
        print("logging to stdout")

else:
    logging.basicConfig(level=logging_level,
                            datefmt=log_params.date_time_format,
                            filename=log_params.log_filename,
                            filemode=log_params.fmode)
    handler = logging.FileHandler(str(log_params.log_filename))
    handler.setFormatter(formatter)
    if log_params.verbose:
        print(f"logging to file: {log_params.log_filename}")

hybrid_logger = logging.getLogger('HybridSim')
hybrid_logger.setLevel(logging_level)
hybrid_logger.addHandler(handler)
logging.getLogger("HybridSim").propagate = False

flicker_logger = logging.getLogger('Flicker')
flicker_logger.setLevel(logging_level)
flicker_logger.addHandler(handler)
logging.getLogger('Flicker').propagate = False

bos_logger = logging.getLogger('HybridBOS')
bos_logger.setLevel(logging_level)
bos_logger.addHandler(handler)
logging.getLogger('HybridBOS').propagate = False

analysis_logger = logging.getLogger('Analysis')
analysis_logger.setLevel(logging_level)
analysis_logger.addHandler(handler)
logging.getLogger('Analysis').propagate = False

opt_logger = logging.getLogger('Optimization')
opt_logger.setLevel(logging_level)
opt_logger.addHandler(handler)
logging.getLogger('Optimization').propagate = False


from pathlib import Path


__version__ = "3.2.0"

ROOT_DIR = Path(__file__).resolve().parent
HOPP_LIBRARY_PATH = ROOT_DIR / "simulation" / "library"
HOPP_RESOURCE_PATH = ROOT_DIR / "simulation" / "resource_files"
# environment variable used to specify a testing environment
TEST_ENV_VAR="TEST"

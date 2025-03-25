from dotenv import load_dotenv, find_dotenv
import os
from hopp import HOPP_LIBRARY_PATH, HOPP_RESOURCE_PATH
from pathlib import Path

developer_nrel_gov_key = ""
developer_nrel_gov_email = ""

def get_model_library_path():
    return os.environ.get("MODEL_LIBRARY_PATH", str(HOPP_LIBRARY_PATH.resolve()))

def get_resource_path():
    return os.environ.get("RESOURCE_PATH", str(HOPP_RESOURCE_PATH.resolve()))

def initialize_resource_path(resource_path):
    if "RESOURCE_PATH" in os.environ:
        return
    
    if resource_path is None:
        resource_path = HOPP_RESOURCE_PATH

    resource_path = Path(resource_path).resolve()
    if not resource_path.is_dir():
        raise ValueError(f"Invalid resource path, {resource_path} does not exist.")
    os.environ["RESOURCE_PATH"] = str(resource_path)
    print(f"HOPP resource path intialized at '{resource_path}'")


def initialize_model_library(model_library_path):
    if "MODEL_LIBRARY_PATH" in os.environ:
        return
    
    if model_library_path is None:
        model_library_path = HOPP_LIBRARY_PATH

    library_path = Path(model_library_path).resolve()
    if not library_path.is_dir():
        raise ValueError(f"Invalid library path, {library_path} does not exist.")
    os.environ["MODEL_LIBRARY_PATH"] = str(library_path)
    print(f"HOPP model library intialized at '{library_path}'")

def set_developer_nrel_gov_key(key: str):
    if os.environ.get("NREL_API_KEY", None) is None:
        os.environ["NREL_API_KEY"] = key
    global developer_nrel_gov_key
    developer_nrel_gov_key = key

def set_developer_nrel_gov_email(email: str):
    if os.environ.get("NREL_API_EMAIL", None) is None:
        os.environ["NREL_API_EMAIL"] = email
    
    global developer_nrel_gov_email
    developer_nrel_gov_email = email

def get_developer_nrel_gov_key():
    
    if os.environ.get("NREL_API_KEY", None) is not None:
        if len(os.environ["NREL_API_KEY"]) == 40:
            return os.environ["NREL_API_KEY"]

    global developer_nrel_gov_key
    if developer_nrel_gov_key is None or len(developer_nrel_gov_key) != 40:
        raise ValueError("Please provide NREL Developer key using `set_developer_nrel_gov_key`"
                        "(`from hopp.utilities.keys import set_developer_nrel_gov_key`) \n"
                        " Ensure your Developer key is set either as a `NREL_API_KEY` Environment Variable or"
                        " using the .env file method. For details on setting up .env, "
                        "please see Section 6 of 'Installing from Source' or "
                        "Section 2 of 'Installing from Package Repositories' in the README.md")
    return developer_nrel_gov_key

def get_developer_nrel_gov_email():
    if os.environ.get("NREL_API_EMAIL", None) is not None:
        return os.environ["NREL_API_EMAIL"]

    global developer_nrel_gov_email
    if developer_nrel_gov_email is None:
        raise ValueError("Please provide NREL Developer email using `set_developer_nrel_gov_email`"
                         "(`from hopp.utilities.keys import set_developer_nrel_gov_email`) \n"
                         " Ensure your Developer email is set either as a `NREL_API_EMAIL` Environment Variable or"
                         " using the .env file method. For details on setting up .env, "
                         "please see Section 6 of 'Installing from Source' or "
                         "Section 2 of 'Installing from Package Repositories' in the README.md")
    return developer_nrel_gov_email

def set_nrel_key_dot_env(path=None):
    if path is None:
        path = os.path.join(os.getcwd(),".env")
    if os.path.exists(path):
        load_dotenv(path)
        NREL_API_KEY = os.getenv("NREL_API_KEY")
        if NREL_API_KEY is not None:
            set_developer_nrel_gov_key(NREL_API_KEY)
        
        NREL_API_EMAIL = os.getenv("NREL_API_EMAIL")
        if NREL_API_EMAIL is not None:
            set_developer_nrel_gov_email(NREL_API_EMAIL)
    
    initialize_resource_path()
    initialize_model_library()
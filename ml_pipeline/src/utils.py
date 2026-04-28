import yaml
from pathlib import Path
    
# This gets the path to: root/
ROOT_DIR = Path(__file__).resolve().parents[2] 

def load_config(filename="config.yaml"):
    config_path = ROOT_DIR / filename
    with open(config_path, "r") as f:
        return yaml.safe_load(f)

def get_path(relative_path):
    """Joins the project root with a relative path"""
    return str(ROOT_DIR / relative_path)
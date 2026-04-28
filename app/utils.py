from pathlib import Path
import yaml

def load_config(filename="config.yaml"):
    # 1. Get the directory of utils.py
    current_dir = Path(__file__).resolve().parent
    
    # 2. Try same folder first (Works for Docker if both are in /app)
    config_path = current_dir / filename
    
    # 3. If not found, try the parent folder (Works for local root setup)
    if not config_path.exists():
        config_path = current_dir.parent / filename
    
    # 4. Final check before opening
    if not config_path.exists():
        raise FileNotFoundError(f"Could not find {filename} in {current_dir} or {current_dir.parent}")
        
    with open(config_path, "r") as f:
        return yaml.safe_load(f)


# from pathlib import Path
# import yaml

# def load_config(filename="config.yaml"):
#     # Get the directory where utils.py is located
#     current_dir = Path(__file__).resolve().parent
#     config_path = current_dir.parent / filename
    
#     with open(config_path, "r") as f:
#         return yaml.safe_load(f)
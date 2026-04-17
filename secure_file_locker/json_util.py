"""
    Module organizes the read/load and write/save operations of the json module.
"""

import json
from pathlib import Path

def opt_json(root: Path, users: dict = None, mode: str = "r") -> dict:
    """
        Opens and handles user.json for reading or writing user data.
        Creates the file if it doesn\'t exist.

        Args:
            root (Path): path of main.py
            users (dict[str, dict]): includes user information (to dump). Default is set to None.
            mode (str): switches between "r" read/load and "w" write/save. Default is set to "r"
        
        Returns:
            users (dict[str, dict]): includes user information (to load).

    """
    
    json_root = root / "user.json"
    
    # mode "r"
    if mode == "r":

        if not json_root.exists():       
            users = {}
        else:
            with open(json_root, "r", encoding = "utf-8") as file:
                try:
                    users = json.load(file)
                    
                except json.JSONDecodeError:
                    users = {}

        return users    

    #mode "w"    
    with open(json_root, "w", encoding = "utf-8") as file:
        json.dump(users, file)
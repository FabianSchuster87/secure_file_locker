"""Set of needed help functions."""
from __future__ import annotations

from cryptography.fernet import Fernet
from hashlib import sha256
from typing import Any

def hash_data(msg: str) -> str:
    """Hashes given string with sha256 and returns hex-string."""
    
    data = msg.encode("UTF-8")
    
    return sha256(data).hexdigest()

def check_input_once(usr_pw: str = None, usr_pin: str = None) -> bool:
    """Checks pin input against user pin (password_hash, pin_hash)"""
    
    if usr_pin is not None and usr_pw is not None:
    
        raise ValueError("More than one argument was given.")

    # compares password input with user password
    elif usr_pw is not None:
    
        return hash_data(input("Please enter your password: ")) == usr_pw
    
    # compares pin input with user pin    
    elif usr_pin is not None:
    
        return hash_data(input("Please enter your authentification pin: ")) == usr_pin
    
    
    else:
    
        raise ValueError("No argument was given")

def key_gen() -> str:
    """Generates a fernet-key."""

    return Fernet.generate_key().decode()

def try_count(tries: int) -> str:
    """Formats message of failed tries."""

    if tries == 1:
        
        return f"{tries} try remains."
    else:
        
        return f"{tries} tries remain."

def set_try(func: Any, *args: Any, tries: int = 3) -> Any | False:
    """Counts tries and returns result or failure after failing all tries."""

    while tries > 0:
        result = func(*args)
        
        # success
        if result:

            return result            
        
        # fail try
        else:
            tries -= 1
            print(try_count(tries))
    
    return False
"""
Organizes and initiates user login and registration.
Creates all needed information (user_name, password, pin, key) in its needed formats.
"""

from pathlib import Path

from helpers import check_input_once, hash_data, key_gen, set_try
from json_util import opt_json

def validate_pin_format(pin: str) -> bool:
    """Checks pin input of correct length and numbers only, and returns succes or failure."""

    # numbers only
    if pin.isdigit():

        # needed length of 6 digits
        if len(pin) != 6:
            print("Length of pin has to be 6 digits.")
            
            return False
        
        # 6 different digits needed
        else:
            usr_pin = []
            for num in pin:

                if num not in usr_pin:
                    usr_pin.append(num)

                else:
                    print("Pin has a doubling number.")
                    
                    return False
            
            print("Pin was created.")

            return True

    else:
        print("Pin need to consists of numbers only.")
        
        return False
    
def check_validate_once() -> str | None:
    """Checks user pin format of accuracy and returns hashed user pin."""

    usr_pin = input("Please enter a 6 different digits long authentification pin: ")

    if validate_pin_format(usr_pin):
        return hash_data(usr_pin)
    
    return None

def user_register(root: Path, users: dict, usr_nm: str) -> dict | None:
    """
    Registers the username and creates all needed information as hash (password, pin, key).
    Saves in and returns users dict (later saved in user.json). 
    
    Args:
        root (Path): parent folder
        users (dict): contains user data
        usr_nm (str): name of new user
    
    Returns:
        users (dict[str, dict]): contains changed user data
    """

    # hashed user password
    usr_hash = hash_data(input("Please enter a password: "))
    print("Password was created.")

    # hashed user pin
    usr_auth = set_try(check_validate_once, tries = 5)
    
    if not usr_auth:
        print("Failed to create pin.")
        
        return None
    
    # users own fernet key
    key = key_gen()

    # add username and correlated information
    users[usr_nm] = {
        "password_hash": usr_hash,
        "pin_hash": usr_auth,
        "key": key,
        }
    
    # writes changed users dict in user_json
    opt_json(root, users, "w")
    print(f"{usr_nm} was created.")

    return users

def user_login(root: Path) -> tuple[bool, dict | None]:
    """
    Asks and processes user data. Registers user if username is unknown.
    Returns the state of success and new user or logged in user.

    Args:
        root (Path): parent folder

    Returns:
        tuple[bool, dict | None]: state of success and user data
    """

    usr_nm = input("Enter Username: ").lower()
    users = opt_json(root)

    # new user is unknown -> Registration
    if usr_nm not in users:

        if input(
            "User doesn\'t exist yet. Do you want to register?\n" \
            "Y or N? "
            ).lower() == "y":
            usr_reg = user_register(root, users, usr_nm)

            if not isinstance(usr_reg, dict):

                return False, None

            return True, usr_reg[usr_nm]
        else:
             
            return False, None

    # user known -> Login
    else:

        if set_try(check_input_once, users[usr_nm]["password_hash"]):
            
            return True, users[usr_nm]
        
        else:
            print("No tries remain. Please try again later.")
            
            return False, None
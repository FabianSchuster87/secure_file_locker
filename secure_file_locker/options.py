"""
Mainfunctions of secure_file_locker
Shows options, takes file data input and navigates user to its choice.
Asks and verifies users pin before de- or encryption. 
"""
import re
import time

from pathlib import Path
from typing import Any

from crypto_util import decrypt_file, encrypt_file
from file_util import load_file, save_file, user_file_input
from helpers import check_input_once, set_try

def options_user(user_data: dict[str, Any], folder_paths: dict[str, Path]) -> bool:
    """
    Takes users file data, navigates user to its desired option and ask its pin beforehand.

    Args:
        user_data (dict[str, dict]): user specified data
        folder_paths (dict[str, Path]): folder names with their correlated paths
    
    Returns:
        bool: state of success
    """
    usr_input = user_file_input()

    if not usr_input:
        
        return False

    # file content and name of loaded user file
    file_loaded, file_name = load_file(usr_input)

    usr_choice = input(
        "Do you want to encrypt or decrypt your file?\n" \
        "Please enter enc / dec or nothing to close: "
        ).strip().lower()
    
    if not usr_choice:

        return False

    # Compares pin after choice
    if set_try(check_input_once, None, user_data["pin_hash"]):

        # Encryption
        if usr_choice == "enc":
            encrypt = encrypt_file(file_loaded, user_data["key"])
            
            if encrypt is None:
                print("Encryption failed.")

                return False
            
            # Cuts .dec
            if file_name.endswith(".dec"):
                file_name = file_name[:-4]
            
            #Cuts old timestamp
            match = re.match(r"^\d{10}_(.+)$", file_name)
            if match:
                file_name = match.group(1)
            
            # Gets time of encryption
            timestamp = int(time.time())
            
            # name of encrypted file
            enc_name = f"{timestamp}_{file_name}.enc"

            file_out = save_file(encrypt, enc_name, folder_paths["encrypted_files"])
            print("Encryption was successful. The file was saved in:\n", file_out)

            return True

        # Decryption    
        elif usr_choice.lower() == "dec":
            decrypt = decrypt_file(file_loaded, user_data["key"])

            if decrypt is None:
                print("Decryption failed.")
                
                return False
            
            # Cuts .enc
            if file_name.endswith(".enc"):
                file_name = file_name[:-4]
            
            # Cuts old timestamp
            match = re.match(r"^\d{10}_(.+)$", file_name)
            if match:
                file_name = match.group(1)

            # Gets time of Decryption
            timestamp = int(time.time())
            
            # name of decrypted file
            dec_name = f"{timestamp}_{file_name}.dec"    
            
            file_out = save_file(decrypt, dec_name, folder_paths["decrypted_files"])
            print("Decryption was successful. The file was saved in:\n", file_out)

        else:
            
            return False
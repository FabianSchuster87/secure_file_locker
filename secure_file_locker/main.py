"""Organizes and starts the secure_file_locker."""

from pathlib import Path

from file_util import create_folder
from options import options_user
from user_util import user_login

# list as constant for fixed creation
FOLDER_LIST = [
    "encrypted_files",
    "decrypted_files"
]
                
# Mainfunction        
if __name__ == "__main__":

    # sets the parent folder as root independent of OS
    root = Path(__file__).resolve().parent
    
    # paths for folders encrypted_files and decrypted_files
    folder_paths = create_folder(root, FOLDER_LIST)    
    
    # loads user with a succesful login
    login_success, usr_loaded = user_login(root)

    # breaks if no user was loaded
    if usr_loaded is None:
        print("See you next time.")
    
    else:

        # starts main operation with succesful login
        if login_success:

            # repeats options until a failure accured or the user closes
            while True:

                if options_user(usr_loaded, folder_paths) == False:
                    print("Thank you for using the secure_file_locker.")
                    break
            
                else:
                    print("Please decide again.")
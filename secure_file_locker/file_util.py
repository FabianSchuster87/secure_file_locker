"""File handling and creation of needed folders."""

from pathlib import Path

def create_folder(path: Path, folder_list: list[str]) -> dict[str, Path]:
        """
        Uses folder_list to create subfolders at given path.

        Args:
            path (Path): location parent folder
            folder_list (list): folders to create

        Returns:
            folder_paths (dict[str, Path]): folder names with their correlated paths  
        """

        # Error handling if path isn't given
        if path is None:
            raise ValueError("No path was given.")

        # correlates path with folder name
        # creates it if not existent
        folder_paths = {}

        for folder in folder_list:
            folder_dir = path / folder
            folder_dir.mkdir(exist_ok=True)
            folder_paths[folder] = folder_dir
        
        # show paths to folders
        print("Folders created successfully")
        print(folder_paths, "\n")

        return folder_paths

def load_file(file_path: Path) -> tuple[bytes, str]:
    """Returns content and name of file at given path."""

    with file_path.open("rb") as file_in:
        
        return file_in.read(), file_path.name

def save_file(file: bytes, file_name: str, folder_path: Path) -> Path:
    """
    Creates a path and saves given file content and name in it.

    Args:
        file (bytes): given file content
        file_name (str): new file_name
        folder_path (Path): to save the new file

    Returns:
        bool: save successful
    """

    save_path = folder_path / file_name    
    
    with save_path.open("wb") as file_out:
        file_out.write(file)
       
        return save_path
    
def user_file_input() -> Path | None:
    """Gets file path (including file name) from user and returns path."""
        
    # Formats string (i.e. Windows) into a readable path
    usr_input = input("Please enter the path inclusive the file name or press Enter to exit: ")

    # Abort if empty
    if usr_input == "":

        return None
    
    input_clean = usr_input.strip().strip('"')
    input_path = Path(input_clean)

    # raises Error if file at given path is missing 
    if not input_path.exists():
        raise ValueError("File doesn\'t exists!")
    
    return input_path
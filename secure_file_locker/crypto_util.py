"""
    Organizes and carries out the decryption and encryption functions
"""

from cryptography.fernet import Fernet

# File decryption
def decrypt_file(file: bytes, key: str) -> bytes | None:
    """
    Decrypts given file with users key and returns its content.

    Args:
        file (bytes): user given file
        key (str): user specified key

    Returns:
        bytes: decrypted file content
    """
    f = Fernet(key.encode())

    return f.decrypt(file)

# File encryption    
def encrypt_file(file: bytes, key: str) -> bytes | None:
    """
    Encrypts given file with users key and returns its content.

    Args:
        file (bytes): user given file
        key (str): user specified key

    Returns:
        bytes: encrypted file content
    """    

    f = Fernet(key.encode())

    return f.encrypt(file)
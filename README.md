# secure_file_locker

A CLI-based file encryption tool built as the final project of a cryptography course 
(velpTEC edutainment). Achieved full marks (30/30).

> This project was developed as a graded course assignment to demonstrate 
> cryptographic concepts in practice. It is not intended for production use.

## What it does

Encrypts and decrypts files using AES-128 (CBC mode with HMAC) via the Fernet 
implementation. Access is protected by user authentication with hashed passwords 
and a PIN confirmation before every action.

## Features

- User registration and login (SHA-256 hashed passwords)
- PIN authentication before every encrypt/decrypt action (attempt-limited)
- AES-128 encryption via Fernet (user-specific keys)
- Supports any file type (tested: txt, pdf, png)
- Timestamped output filenames
- Auto-creates folder structure on startup
- Simple CLI menu

## Requirements

- Python 3.14
- `cryptography` library: `pip install cryptography`

## Usage

```bash
cd secure_file_locker
python main.py
```

On first run, the folders `encrypted_files` and `decrypted_files` are created 
automatically. Register a new user or log in, then provide the file path and 
choose encrypt or decrypt.

## Project Structure

| File | Purpose |
|------|---------|
| `main.py` | Entry point, folder setup, login flow |
| `options.py` | File input and action selection |
| `user_util.py` | Login, registration, PIN validation |
| `file_util.py` | File loading, saving, path input |
| `crypto_util.py` | Fernet encrypt/decrypt |
| `json_util.py` | Read/write user.json |
| `helpers.py` | Hashing, key generation, attempt limiting |

## Security Notes

- No plaintext passwords or PINs stored
- SHA-256 used for one-way hashing only
- Individual Fernet key per user
- Attempt-limited password and PIN inputs

## Documentation

A detailed project documentation (German) is included: 
`Dokumentation_Kryptografie.pdf`
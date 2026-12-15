# python-login-system

A secure Python CLI authentication system featuring user registration, salted PBKDF2-SHA256 password hashing, persistent JSON storage, and login attempt limits.

## Features
- **Salted Password Hashing:** Uses `hashlib.pbkdf2_hmac` with a unique 16-byte random salt (`os.urandom`) per user.
- **Persistent Storage:** Saves registered accounts to a local `users.json` file (ignored by Git via `.gitignore`).
- **Brute-Force Protection:** Locks login after 3 failed attempts.
- **Hidden Input:** Masks passwords in the terminal using `getpass`.

## How to Run
```bash
python login.py
```

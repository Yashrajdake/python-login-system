import getpass
import hashlib
import json
import os

DATA_FILE = "users.json"
MAX_ATTEMPTS = 3


def hash_password(password: str, salt: bytes | None = None) -> str:
    if salt is None:
        salt = os.urandom(16)
    pwd_hash = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 100_000)
    return f"{salt.hex()}:{pwd_hash.hex()}"


def verify_password(password: str, stored_value: str) -> bool:
    try:
        salt_hex, hash_hex = stored_value.split(":")
        salt = bytes.fromhex(salt_hex)
        expected_hash = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 100_000)
        return expected_hash.hex() == hash_hex
    except ValueError:
        return False


def load_users() -> dict:
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    default_users = {
        "yashraj": hash_password("gsoc2026"),
        "admin": hash_password("python123"),
    }
    save_users(default_users)
    return default_users


def save_users(users: dict) -> None:
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(users, f, indent=2)


def register(users: dict) -> None:
    print("\n--- New User Registration ---")
    username = input("Choose a username: ").strip().lower()

    if not username:
        print("Username cannot be empty.")
        return

    if username in users:
        print("Username already exists. Try logging in or pick another name.")
        return

    password = getpass.getpass("Choose a password: ")
    confirm = getpass.getpass("Confirm password: ")

    if not password:
        print("Password cannot be empty.")
        return

    if password != confirm:
        print("Passwords do not match. Registration canceled.")
        return

    users[username] = hash_password(password)
    save_users(users)
    print(f"Account '{username}' registered and saved!")


def login(users: dict) -> bool:
    print("\n--- User Login ---")
    attempts_left = MAX_ATTEMPTS

    while attempts_left > 0:
        username = input("Username: ").strip().lower()
        password = getpass.getpass("Password: ")

        if username in users and verify_password(password, users[username]):
            print(f"\nAccess granted! Welcome back, {username}.")
            return True

        attempts_left -= 1
        if attempts_left > 0:
            print(f"Invalid credentials. Attempts remaining: {attempts_left}\n")
        else:
            print("\nAccount locked: Maximum login attempts exceeded.")

    return False


def main() -> None:
    users = load_users()
    while True:
        print("\n=== CLI Auth System ===")
        print("1. Register")
        print("2. Login")
        print("3. Exit")
        choice = input("Select an option (1-3): ").strip()

        if choice == "1":
            register(users)
        elif choice == "2":
            login(users)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1, 2, or 3.")


if __name__ == "__main__":
    main()

def load_common_passwords(file_path: str) -> set[str]:
    """Reads the password blacklist once and stores it in a high-performance set."""
    try:
        with open(file_path, "r") as file:
            # Using a set compression provides O(1) constant-time lookup complexity
            return {line.strip() for line in file}
    except FileNotFoundError:
        print(f"⚠️ Warning: {file_path} not found. Proceeding with an empty blacklist.")
        return set()


def check_password(password: str, blacklist: set[str]) -> None:
    """Evaluates password strength by verifying its existence inside the blacklist hash table."""
    if password in blacklist:
        print(f"❌ '{password}' is a common password and highly vulnerable!")
    else:
        print("✅ Unique! Your password is not in the common data lists.")


def main():
    # Step 1: Load the external database ONCE at startup
    blacklist_set = load_common_passwords("passwords.txt")

    # Step 2: Handle user interface interaction
    user_password: str = input("Enter your password: ").strip()

    # Pythonic evaluation of empty inputs or whitespace blocks
    if not user_password:
        print("Invalid Password. It cannot be empty.")
        return

    # Step 3: Run the instant lookup operation
    check_password(user_password, blacklist_set)


if __name__ == '__main__':
    main()
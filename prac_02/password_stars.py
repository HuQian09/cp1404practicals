"""Get a valid password and display matching asterisks."""

MINIMUM_PASSWORD_LENGTH = 8


def main():
    """Get password and print one asterisk per character."""
    password = get_password()
    print_asterisks(password)


def get_password():
    """Get a password with at least the minimum required length."""
    password = input("Enter password: ")
    while len(password) < MINIMUM_PASSWORD_LENGTH:
        print(f"Password must be at least {MINIMUM_PASSWORD_LENGTH} characters")
        password = input("Enter password: ")
    return password


def print_asterisks(password):
    """Print asterisks matching the password length."""
    print("*" * len(password))


main()

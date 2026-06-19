"""
Emails
Estimate: 25 minutes
Actual:   22 minutes
"""


def main():
    """Store emails and names in a dictionary."""
    email_to_name = {}
    email = input("Email: ")
    while email != "":
        name = extract_name(email)
        confirmation = input(f"Is your name {name}? (Y/n) ").upper()
        if confirmation not in ("", "Y"):
            name = input("Name: ")
        email_to_name[email] = name
        email = input("Email: ")

    print()
    for email, name in email_to_name.items():
        print(f"{name} ({email})")


def extract_name(email):
    """Extract a likely name from an email address."""
    prefix = email.split("@")[0]
    parts = prefix.split(".")
    return " ".join(parts).title()


main()

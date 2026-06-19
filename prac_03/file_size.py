"""Count lines in files until the user enters a blank filename."""


def main():
    """Prompt for filenames and display their line counts."""
    filename = input("Enter filename: ")
    while filename != "":
        try:
            line_count = count_lines(filename)
            print(f"{filename} has {line_count} lines.")
        except FileNotFoundError:
            print(f"ERROR: {filename} does not exist.")
        filename = input("Enter filename: ")


def count_lines(filename):
    """Return the number of lines in a file."""
    with open(filename, "r") as in_file:
        return sum(1 for _ in in_file)


main()

"""
CP1404/CP5632 Practical
Data file -> lists program
"""

FILENAME = "subject_data.txt"


def main():
    """Program to load and display subject data from file."""
    subject_details = load_subject_details(FILENAME)
    display_subject_details(subject_details)


def load_subject_details(filename=FILENAME):
    """Read data from file formatted like: subject,lecturer,number of students."""
    subject_details = []
    input_file = open(filename)
    for line in input_file:
        parts = line.strip().split(",")
        subject_details.append([parts[0], parts[1], int(parts[2])])
    input_file.close()
    return subject_details


def display_subject_details(subject_details):
    """Display subject details."""
    for subject_code, lecturer, student_count in subject_details:
        print(f"{subject_code} is taught by {lecturer:<12} and has {student_count:3} students")


main()

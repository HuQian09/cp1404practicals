"""
CP1404/CP5632 Practical
Debugging exercise: almost-working version of a CSV scores file program.
The scores.csv file stores scores for each subject for 10 people.
This code reads the lines into lists, saves the first line as a list of subject codes and
converts the rest of the lines from a list of strings into a list of numbers,
which it then prints with the maximum value for that subject.
Nice. Except, it’s broken! It reads the lists per user not per subject so the results are incorrect.
Use the debugger to follow what it's doing... then fix it.
"""


def main():
    """Read and display student scores from scores file."""
    scores_file = open("scores.csv")
    scores_data = scores_file.readlines()
    subjects = scores_data[0].strip().split(",")
    subject_scores = [[] for _ in subjects]
    for score_line in scores_data[1:]:
        score_strings = score_line.strip().split(",")
        score_numbers = [int(value) for value in score_strings]
        for i, score in enumerate(score_numbers):
            subject_scores[i].append(score)
    scores_file.close()

    print(f"{'Subject':<8} {'Min':>3} {'Max':>3} {'Average':>7}")
    for i, subject in enumerate(subjects):
        scores = subject_scores[i]
        average = sum(scores) / len(scores)
        print(f"{subject:<8} {min(scores):>3} {max(scores):>3} {average:>7.1f}")
        print()


main()

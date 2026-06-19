"""
CP1404/CP5632 - Practical
Program to determine score status
"""
import random


def main():
    """Get user and random scores and print their results."""
    score = float(input("Enter score: "))
    result = determine_score_status(score)
    print(f"User score {score} is {result}")
    if result == "Excellent":
        print("You get a prize!")

    random_score = random.randint(0, 100)
    print(f"Random: {random_score} = {determine_score_status(random_score)}")


def determine_score_status(score):
    """Determine the result for a score."""
    if score < 0 or score > 100:
        return "Invalid score"
    if score >= 90:
        return "Excellent"
    if score >= 50:
        return "Passable"
    return "Bad"


if __name__ == "__main__":
    main()

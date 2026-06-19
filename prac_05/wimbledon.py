"""
Wimbledon
Estimate: 35 minutes
Actual:   30 minutes
"""

import csv

FILENAME = "wimbledon.csv"
COUNTRY_INDEX = 1
CHAMPION_INDEX = 2


def main():
    """Read Wimbledon data and display champions and countries."""
    records = load_records(FILENAME)
    champion_to_wins = count_champion_wins(records)
    countries = get_champion_countries(records)
    display_results(champion_to_wins, countries)


def load_records(filename):
    """Load Wimbledon records from CSV file."""
    with open(filename, "r", encoding="utf-8-sig") as in_file:
        reader = csv.reader(in_file)
        next(reader)
        return list(reader)


def count_champion_wins(records):
    """Return a dictionary of champion names to number of wins."""
    champion_to_wins = {}
    for record in records:
        champion = record[CHAMPION_INDEX]
        champion_to_wins[champion] = champion_to_wins.get(champion, 0) + 1
    return champion_to_wins


def get_champion_countries(records):
    """Return the set of countries that have won Wimbledon."""
    return {record[COUNTRY_INDEX] for record in records}


def display_results(champion_to_wins, countries):
    """Display Wimbledon champion counts and countries."""
    print("Wimbledon Champions:")
    for champion, wins in champion_to_wins.items():
        print(champion, wins)
    print()
    print(f"These {len(countries)} countries have won Wimbledon:")
    print(", ".join(sorted(countries)))


main()

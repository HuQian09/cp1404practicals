"""CP1404/CP5632 Practical - Loops."""

for i in range(1, 21, 2):
    print(i, end=" ")
print()

print("a.", end=" ")
for i in range(0, 101, 10):
    print(i, end=" ")
print()

print("b.", end=" ")
for i in range(20, 0, -1):
    print(i, end=" ")
print()

number_of_stars = int(input("Number of stars: "))
print("c.", "*" * number_of_stars)

number_of_lines = int(input("Number of lines: "))
print("d.")
for i in range(1, number_of_lines + 1):
    print("*" * i)

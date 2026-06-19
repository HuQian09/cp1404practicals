"""Explore Python random functions."""

import random

# Line 1 produces an integer from 5 to 20 inclusive.
# The smallest possible value is 5 and the largest possible value is 20.
print(random.randint(5, 20))

# Line 2 produces one of 3, 5, 7 or 9.
# The smallest possible value is 3 and the largest possible value is 9.
# It cannot produce 4 because the step is 2 from an odd starting number.
print(random.randrange(3, 10, 2))

# Line 3 produces a floating-point number from 2.5 to 5.5.
# The smallest possible value is 2.5 and the largest possible value is 5.5.
print(random.uniform(2.5, 5.5))

print(random.randint(1, 100))

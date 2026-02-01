# Timed Challenge Question (timed_challenge.txt)
# Group 2 – Fast Lookup / Uniqueness
# 7. First Repeated Value
# Return the first value that repeats in the collection.
# Input: [1, 4, 3, 5, 3, 2, 1]
# Output: 3


def first_repeated_value(values):
    """
    Returns the first value that appears more than once in the list.
    If no duplicates exist, return None.
    """
    if not isinstance(values, list):
        raise TypeError("Input must be a list")

    seen = set()
    for val in values:
        if val in seen:
            return val
        seen.add(val)
    return None

# Testing the Solution


# Normal case
print(first_repeated_value([1, 4, 3, 5, 3, 2, 1]))   # Expected: 3

# No duplicates
print(first_repeated_value([1, 2, 3, 4, 5]))   # Expected: None

# Empty list
print(first_repeated_value([]))   # Expected: None

# Single element
print(first_repeated_value([42]))   # Expected: None

# All duplicates
print(first_repeated_value([7, 7, 7, 7]))   # Expected: 7

# Wrong type 
try:
    print(first_repeated_value("12345"))
except TypeError as e:
    print("Error:", e)


"""
Reflection

The timed challenge saw me attempt the “First Repeated Value” problem and use a set as my primary data structure. This is an appropriate choice since a set ensures that all elements are distinct and allows us to check, on average, in constant time, making insertions and lookups fast. This allows us to scan through the list once, keeping track of which elements have appeared, and thus keeping our time complexity at O(n). Once an element is found that is already in our set, we can immediately return that element as our first repeated value.

The time constraint had a significant impact on my solution. I decided to stick to a solution that is simple, easy to read, and effective, rather than trying to be too clever and innovative. I wanted to be sure that I could write a solution within the time constraint and that I knew it to be correct. This is similar to a real-world interview, in which a simple and effective solution is more important than a clever and complex solution.

Under a time constraint, I had to sacrifice a certain level of error checking. I decided to check if the input is a list, but I did not attempt to check if all elements in the list are of a certain type. I also had to sacrifice a certain level of object-oriented programming in favor of a more procedural solution, which is shorter and easier to read under a time constraint.
"""

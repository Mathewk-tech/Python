# Given a string, find the first character that does not repeat anywhere in the string. Return None if all characters repeat.



# Input: "Hello"

# Output: "H"
# Input: "Swiss"
# Output: "w"


def non_repeating_char(x):
    counts = {}

    for char in x:
        counts[char] = counts.get(char, 0) + 1

    for char in x:
        if counts[char] == 1:
            return char
    return None
print(non_repeating_char("Swiss"))
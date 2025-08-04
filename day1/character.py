def non_repeating_char(x):
    counts = {}

    for char in x:
        counts[char] = counts.get(char, 0) + 1

    for char in x:
        if counts[char] == 1:
            return char
    return None

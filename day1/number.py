# Given a list containing n distinct numbers from 0 to n, find the missing number.



# Input: [3, 0, 1]

# Output: 2


def missing_number(number):
    n = len(number)
    return n * (n + 1) // 2 - sum(number)

print(missing_number([3, 0, 1])) 

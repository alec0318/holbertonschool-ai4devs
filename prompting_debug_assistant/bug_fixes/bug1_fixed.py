def sum_up_to(n):
    """Return the sum of all numbers from 1 to n."""
    total = 0
    for number in range(1, n + 1):
        total += number
    return total


result = sum_up_to(5)
print(result)

assert sum_up_to(5) == 15
assert sum_up_to(1) == 1
assert sum_up_to(0) == 0

def sum_up_to(n):
    """Return the sum of all numbers from 1 to n."""
    total = 0
    for number in range(1, n):
        total += number
    return total


result = sum_up_to(5)
print(result)

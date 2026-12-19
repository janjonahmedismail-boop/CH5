#Define a few utility functions and place them in a module file (e.g., my_utils.py). Then, write a separate Python program that imports the module and calls those functions.
def is_even(n):
    return n % 2 == 0

def clamp(x, low, high):
    if x < low:
        return low
    if x > high:
        return high
    return x

def avg(nums):
    if not nums:
        return 0
    return sum(nums) / len(nums)

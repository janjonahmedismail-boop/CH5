#Create a second module file containing a function with the EXACT SAME NAME (but different behavior) as one in Exercise 1. In a third main application file, import BOTH modules and successfully call all functions from both without name collisions!
def avg(nums):
    if not nums:
        return 0
    return round(sum(nums) / len(nums))

def is_positive(n):
    return n > 0

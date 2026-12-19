#Create a second module file containing a function with the EXACT SAME NAME (but different behavior) as one in Exercise 1. In a third main application file, import BOTH modules and successfully call all functions from both without name collisions!
import my_utils
import extra_utils
from extra_utils import avg as rounded_avg

nums = [2, 5, 6]

print(my_utils.is_even(4))
print(my_utils.clamp(15, 0, 10))
print(my_utils.avg(nums))

print(extra_utils.avg(nums))
print(rounded_avg(nums))
print(extra_utils.is_positive(-3))

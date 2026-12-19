#Write a program using sys.argv that converts numeric command-line arguments into numbers, then calculates and prints both their total sum and their average value.
import sys

nums = []
for arg in sys.argv[1:]:
    try:
        nums.append(float(arg))
    except ValueError:
        pass

if not nums:
    print("No numbers provided.")
else:
    total = sum(nums)
    avg = total / len(nums)
    print("Sum:", total)
    print("Average:", avg)

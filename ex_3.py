#Write a program using sys.argv that reads all command-line arguments passed by the user (excluding the script name), sorts them, and prints the sorted result.
import sys

args = sys.argv[1:]
args.sort()
print(args)

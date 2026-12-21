import sys

ideal_temp = 95.5
current_temp = 95.49

print(f"Ideal temp: {ideal_temp}")
print(f"Current temp: {current_temp}")

print(f"Diff temp: {ideal_temp - current_temp}") # getting wrong data with precision (that extra .499999999), would change with just 95.49
print(sys.float_info)


# Old way - precision issue
# ideal_temp = 95.5
# current_temp = 95.499999999

# print(f"Ideal temp: {ideal_temp}")
# print(f"Current temp: {current_temp}")

# print(f"Diff temp: {ideal_temp - current_temp}") # getting wrong data with precision (that extra .499999999), would change with just 95.49



# ideal_temp = 95.5
# current_temp = 95.49

# print(f"Ideal temp: {ideal_temp}")
# print(f"Current temp: {current_temp}")

# print(f"Diff temp: {ideal_temp - current_temp}") # getting right data
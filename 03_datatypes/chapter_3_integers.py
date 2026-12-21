# Integer

black_tea_grams = 14
ginger_grams = 3

total_grams = black_tea_grams + ginger_grams
print(f"total grams of base tea is ${total_grams}")

remaining_tea = black_tea_grams - ginger_grams
print(f"remaining grams of tea is ${remaining_tea}")

milk_in_litres = 7
servings = 4
milk_per_serving = milk_in_litres / servings   # single division - gets decimal value
print(f"Milk per serving is {milk_per_serving}")

total_tea_bags = 7
pots = 4
bags_per_pot = total_tea_bags // pots    # double division - gets whole number only, ignores decimal
print(f"Whole tea bag per pots: {bags_per_pot}")


total_cardimum_pods = 10
pods_per_cup = 3
left_over_pods = total_cardimum_pods % pods_per_cup
print(f"Leftover C pods: ${left_over_pods}")

base_flavour_strength = 2
scale_factor = 3
powerful_flavour = base_flavour_strength ** scale_factor
print(f"Scaled flavoured strength: ${powerful_flavour}")

total_tea_leaves_harvested = 1_000_000_000  # _ is for readibility purpose
print(f"total team leaves harvested: {total_tea_leaves_harvested}")
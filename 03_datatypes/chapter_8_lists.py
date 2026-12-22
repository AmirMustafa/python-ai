ingredients = ["water", "milk", "black tea"]
ingredients.append("sugar")  # adds to the end of list

print(f"Ingredients are: {ingredients}")

ingredients.remove("water")
print(f"Ingredients are: {ingredients}") # remove "water", whereever in list

spice_options = ["ginger", "cardamom"]
chai_ingredients = ["water", "milk"]

chai_ingredients.extend(spice_options) # prints like this of js [...chai_ingredients, ...spice_options]
print(f"chai: {chai_ingredients}")

chai_ingredients.insert(2, "black_tea")
print(f"chai: {chai_ingredients}")

last_added = chai_ingredients.pop() # removes last item from list
print(f"deleted item: {last_added}")
print(f"chai: {chai_ingredients}")

chai_ingredients.reverse()  # last index first and gets reversed - [A,B,C] -> [C,B,A]
print(f"chai reverse: {chai_ingredients}")

chai_ingredients.sort()  # sorts alphabetically
print(f"chai sort: {chai_ingredients}")

sugar_levels = [1,2,3,4,5]

print(f"Max sugar level: {max(sugar_levels)}") # max value from list
print(f"Min sugar level: {min(sugar_levels)}") # min value from list

# Operator overloading
base_liquid = ["water", "milk"]
extra_flavour = ["ginger"]

full_liquid_mix = base_liquid + extra_flavour
print(f"Full liquid mix: {full_liquid_mix}")

strong_brew = ["black coffee"] * 3
print(f"Strong brew: {strong_brew}")

strong_brew = ["black coffee", "hot water"] * 3
print(f"Strong brew: {strong_brew}")

raw_spice_data = bytearray(b"CINNAMON")
raw_spice_data = raw_spice_data.replace(b"CINNA", b"CARD")
print(f"Bytes: {raw_spice_data}")
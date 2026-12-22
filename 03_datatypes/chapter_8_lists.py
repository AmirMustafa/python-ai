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

print(f"Max sugar level: {max(sugar_levels)}")
print(f"Min sugar level: {min(sugar_levels)}")
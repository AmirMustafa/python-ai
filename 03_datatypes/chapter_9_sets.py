essential_spices = {"cardamom", "ginger", "cinnamon"}
optional_spices = {"cloves", "ginger", "black_pepper"}

all_spices = essential_spices | optional_spices  # union in set - get all unique data
print(f"All spices: {all_spices}")

common_spices = essential_spices & optional_spices # intersection - get common spices
print(f"Common spices: {common_spices}")

only_in_essential = essential_spices - optional_spices # gets spices only in essential and not in optional
print(f"only in essentials: {only_in_essential}")

# membership test - is value inside set
print(f"Is 'cloves' in optional spices: { 'cloves' in optional_spices }")


# frozen set

s = {1, 2, 3}
s.add(4)
print(s)        # {1, 2, 3, 4}

f = frozenset([1, 2, 3])
print(2 in f)   # True
f.add(4)        # AttributeError: can't change a frozenset
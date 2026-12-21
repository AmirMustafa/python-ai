masala_spices = ("cardmom", "cloves", "cinnamon") # tuples - core idea it cannot be modified

(spice1, spice2, spice3) = masala_spices  # way to extract / unpack / destructure data from tuples

print(f"Main masala spices: {spice1}, {spice2}, {spice3}")

ginger_ratio, cardamom_ratio = 2,1 # behind the scene possible due to tuple i.e. (2,1)
print(f"Ration G: {ginger_ratio}, C: {cardamom_ratio}")

ginger_ratio, cardamom_ratio = cardamom_ratio, ginger_ratio
print(f"Ration G: {ginger_ratio}, C: {cardamom_ratio}") # Easy way to swap the data


#membership testing - checking value inside tuple

print(f"Is ginger inside masala_spices: {'ginger' in masala_spices}")
print(f"Is cardamom inside masala_spices: {'cardmom' in masala_spices}")
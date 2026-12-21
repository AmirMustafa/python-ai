chai_type = "Ginger chai"
customer_name = "Shumaila"

print(f"Order for {customer_name} : {chai_type} please !")

chai_description = "Aromatic and Bold"

print(f"First word: {chai_description[0:7]}")

print(f"First word: {chai_description[0:8]}")


print(f"First word: {chai_description[0:8:1]}") # 1st - start index, 2nd (n-1 index), 3rd step character, 1 - show every char

print(f"First word: {chai_description[:8]}") # We can skip 0 - if start with 0

print(f"Last word: {chai_description[12:]}") # start index = 12, not provided last index as 

print(f"rotate word: {chai_description[::-1]}") # rotate string

# Working with foreign strings

label_text = "Chai Spécial"
encoded_label = label_text.encode("utf-8")
print(encoded_label)

decoded_label = encoded_label.decode("utf-8")
print(decoded_label)
is_boiling = True
stir_count = 5

total_actions = stir_count + is_boiling  # upcasting - True converts to 0
print(f"Total actions: {total_actions}")

milk_present = 0 # no milk
print(f"Is there milk? {bool(milk_present)}") # 0 - converted to True


milk_present = 1000 # no milk
print(f"Is there milk? {bool(milk_present)}") # 10000 - converted to True

milk_present = "Amir" # no milk
print(f"Is there milk? {bool(milk_present)}") # Amir - converted to True


milk_present = 0 # no milk
print(f"Is there milk? {bool(milk_present)}") # 0 - converted to False


milk_present = None # no milk
print(f"Is there milk? {bool(milk_present)}") # None - converted to False

water_hot = True
tea_added = False
can_serve_tea = water_hot and tea_added # logical and

print(f"Can serve chai? {can_serve_tea}")
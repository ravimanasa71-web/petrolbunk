
fuel = input("Fuel type (petrol/diesel):")
qty = float(input("Quantity in liters: "))
rate = float(input("Price in liters: "))
Total =int(input("Total cost:"))


Total = qty * rate
print("/n fuel type:", fuel)
print("Quantity:", qty, "liters")
print("Rate:", rate)
print("Total cost:", Total)
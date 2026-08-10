#Parking Fee Calculator

hours = float(input("Enter hours parked: "))

if hours <= 2:
    base_charge = hours * 30
elif hours <= 5:
    base_charge = hours * 25
else:
    base_charge = hours * 20

if base_charge > 150:
    total_charge = base_charge + 20
else:
    total_charge = base_charge

print("Total charge: ₹", total_charge)

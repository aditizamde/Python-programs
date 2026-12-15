units = 122
rate = 9
meter_charge = 50
previous_due = 100

bill = units * rate
total = bill + meter_charge + previous_due

print(f"Units Used: {units}")
print(f"Rate per unit: {rate}")
print(f"Electricity Bill: {bill}")
print(f"Meter Charge: {meter_charge}")
print(f"Previous Due:{previous_due}")
print(f"Total Amount: {total}")
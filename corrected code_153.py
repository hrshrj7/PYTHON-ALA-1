print("Depreciation Tracker")
value = float(input("Enter initial value: "))
initial_value = value
rate = float(input("Enter depreciation rate: "))
years = int(input("Enter years: "))
i = 1
while i <= years:
    value = value - (value * rate / 100)
    print("Year", i, "Value:", value)
    if value < 0:
        print("Invalid negative value")
        break
    i = i + 1
print("Final Value:", value)
if value > initial_value:
    print("Logic error")
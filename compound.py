# Compound Interest Calculator
principal = 0
rate = 0
time_period = 0

while principal <= 0:
    principal = float(input("Enter the principal amount: "))
    if principal <= 0:
        print("Principal cannot be less than or equal to zero.")

while rate <= 0:
    rate = float(input("Enter the interest rate: "))
    if rate <= 0:
        print("Interest rate cannot be less than or equal to zero.")

while time_period <= 0:
    time_period = int(input("Enter the time in years: "))
    if time_period <= 0:
        print("Time cannot be less than or equal to zero.")

total = principal * pow((1 + rate / 100), time_period)
print(f"Balance after {time_period} year/s: ${total:,.2f}")
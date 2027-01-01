# Electricity Bill Estimator (sample rate)
units = int(input("Enter electricity units used: "))

if units < 0:
    print("Enter valid units")
elif units <= 100:
    bill = units * 2
elif units <= 200:
    bill = 100 * 2 + (units - 100) * 3
else:
    bill = 100 * 2 + 100 * 3 + (units - 200) * 5

if units >= 0:
    print("Estimated bill: Rs.", bill)

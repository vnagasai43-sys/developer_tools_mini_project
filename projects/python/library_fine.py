# Library Fine Calculator
days = int(input("Enter days late: "))

if days <= 0:
    print("No fine")
else:
    fine = days * 2
    print("Library fine: Rs.", fine)

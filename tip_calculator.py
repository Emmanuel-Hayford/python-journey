print("Welcome to the Tip Calculator")
total_bill = float(input("What is your total bill? "))
tips = float(input("How much do you want to give as tips? "))

people = int(input("How many people are to split the bill? "))
total2_bill = float((total_bill + tips) / people)
print("Each is to pay total2_bill.")

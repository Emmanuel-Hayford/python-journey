print("Welcome to the Tip Calculator!!!")
total_bill = float(input("What is your total bill? "))  #float to capture decimals as well
tips = float(input("How much do you want to give as tips? "))

people = int(input("How many people are to split the bill? "))  #int to convert from string to whole numbers
total2_bill = float((total_bill + tips) / people)
print(f"Each is to pay {total2_bill:.2f}.")  #:.2f converts it to 2dp)
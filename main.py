
# Monthly Expense Calculator


salary = int(input("Enter your monthly salary: "))
 
rent=(int(input("Enter your monthly rent: "))) 

food = salary * 0.20

# transport calculation
driving=int(input("Enter your total driving distance in km per day: "))
milage = int(input("Enter your bike/car milage: "))
transport =((driving / milage)*30*110)  # Assuming fuel cost is 110 per litre

#Electri Bill
electricity_bill = int(input("Enter your monthly electricity bill: "))

# other expenses
others = salary * 0.10

# total expense and savings calculation
total_expense = rent + food + transport + electricity_bill + others
savings = salary - total_expense

# print the details

print("Monthly Expense Details")
print("Rent:", rent)
print("Food:", food)
print("Transport:", transport)
print("Other expenses:", others)
print("Total expenses:", total_expense)
print("Savings:", savings)

# savings evaluation

if savings > 10000:
    print("Excellent savings")
elif savings > 5000:
    print("Good savings")
elif savings > 0:
    print("Low savings")
else:
    print("You are overspending")

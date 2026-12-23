due = 50

while due > 0:
    print("Amount Due:", due)
    coin = int(input("Insert coin:"))
    if coin in [5, 10, 25,]:
        due -= coin 
print("Change Owed:", abs(due))
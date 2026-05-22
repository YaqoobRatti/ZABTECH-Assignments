print("WELCOME USER")

bill = float(input("what is the total bill" ))

tip = int(input("what tip would you like to give: 10, 12, or 15%"))

tip_decimal = tip / 100

people = int(input("how many people are spliting the bill?"))

total_bill = bill + (bill * tip_decimal)

per_person = total_bill / people

print(f"Each sperson paying: ${per_person:.2f}")
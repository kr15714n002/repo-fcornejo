import math
#Price and numbers of the meals
child_meal = float(input(f"Enter the price of the child's meal: "))
adult_meal = float(input(f"Enter the price of the adult's meal: "))
number_of_children = int(input(f"Enter the number of children: "))
number_of_adults = int(input(f"Enter the number of adults: "))

#Subtotal without taxes
subtotal = (child_meal * number_of_children) + (adult_meal * number_of_adults)
print(f"The total price of the meals without taxes is ${subtotal:.2f}")

#Tax rate
tax_rate = float(input(f"What is the sales tax rate?: "))
sales_tax = (subtotal * tax_rate) / 100
print(f"The tax sales are ${sales_tax:.2f}")

#Total price to pay
total = sales_tax + subtotal
print(f"The total price to pay is ${total:.2f}")

#
payment_amount = float(input(f"What is the payment amount?: "))
change = payment_amount - total
print(f"The change for the user is ${change:.2f} ")
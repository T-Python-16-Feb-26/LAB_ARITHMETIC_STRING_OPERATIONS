#LAB1 in Python Bootcamp

price = 2.99
quantity = 3
tax_rate = 7.5
subtotal = price * quantity
tax = subtotal * (tax_rate / 100)
total = subtotal + tax

print("Price of item: ${}".format(price))
print("Quantity: {}".format(quantity))
print("Tax rate: {}%".format(tax_rate))

print("\nSubtotal: ${}".format(subtotal))
print("Tax: ${:.2f}".format(tax))
print("Total: ${:.2f}".format(total))

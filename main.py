price = 3.00
quantity = 5
tax_rate = 7.5
subtotal = 3.00 * 5
tax = subtotal * (tax_rate / 100)
total = tax + subtotal

print(f"Price of item: ${price}")
print(f"Quantity: {quantity}")
print(f"Tax rate: {tax_rate}%\n")
print(f"Subtotal: ${subtotal}")
print(f"Tax: ${tax}")
print(f"Total: ${total}")

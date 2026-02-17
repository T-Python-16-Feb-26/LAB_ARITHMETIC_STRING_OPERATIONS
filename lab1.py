price = 2.99
quantity = 3
tax_rate = 7.5

subtotal = price * quantity
tax = subtotal * (tax_rate / 100)
total = subtotal + tax

print("Price of item: ${:.2f}\nQuantity: {}\nTax rate: {}%".format(price, quantity, tax_rate))
print()
print("Subtotal: ${:.2f}\nTax: ${:.2f}\nTotal: ${:.2f}".format(subtotal, tax, total))
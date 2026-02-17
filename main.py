price = 3
quantity = 4
tax_rate = 0.020
subtotal = price*quantity
tax = subtotal*tax_rate
total = subtotal + tax
print(f"Price of item:${price:.2f}")
print(f"quantity:{quantity}")
print(f"Tax rate:{tax_rate*100}%")
print()
print (f"Subtotal: ${subtotal:.2f}")
print (f"Tax: ${tax:.2f}")
print (f"Total: ${total:.2f}")

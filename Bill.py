price ,quantity ,tax_rate = 2.99 ,3 ,7.5

subtotal = price * quantity
tax = round((tax_rate/100) * subtotal,2)
total = subtotal + tax

print(f"Price of item: ${price}")
print(f"Quantity: {quantity}")
print(f"Tax rate: {tax_rate}%\n")

print(f"Subtotal: ${subtotal}")
print(f"Tax: ${tax}")
print(f"Total: ${total}")


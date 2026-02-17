price = 2.99

quantity= 3

tax_rate = 15

subtotal= price * quantity

tax= round(subtotal * (tax_rate/100),2)

total= subtotal + tax

print(f"Price of item: ${price}")
print(f"Quantity: {quantity}")
print(f"Tax rate: {tax_rate}%")

#Print the subtotal, tax, and total costs, formatted as currency.
print(f"Subtotal: ${subtotal}")
print(f"Tax: ${tax}")
print(f"Total: ${total}")

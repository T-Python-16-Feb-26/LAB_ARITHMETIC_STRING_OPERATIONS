price:float = 2.99
quantity:int = 3
tax_rate:float = 0.075

# To Calculate subtotal
subtotal:float = price * quantity

# To Calculate tax
tax:float = subtotal * tax_rate

# To Calculate total cost
total:float = subtotal + tax

# To print the subtotal, tax, and total
print(f"Price of item: ${price:.2f}")
print(f"Quantity: {quantity}")
print(f"Tax rate: {tax_rate:.1%}")
print()
print(f"Subtotal: ${subtotal:.2f}")
print(f"Tax: ${tax:.2f}")
print(f"Total: ${total:.2f}")
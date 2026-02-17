price = 2.99
quantity = 3
taxrate = 7.5

subtotal = price * quantity
tax = subtotal * (taxrate/100)
total = subtotal + tax

print(f"price of item: ${price:.2f}")
print(f"quantity: {quantity}")
print(f"tax rate: {taxrate}%")


print (f"${subtotal:.2f} for the subtotal")
print(f"${tax:.2f} for the tax")
print(f"${total:.2f} for the total cost ")


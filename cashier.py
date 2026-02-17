price=float(input("Enter the price: "))

quantity=int(input("Enter the quantity: "))

tax_rate=0.075

subtotal= price*quantity

#print(subtotal)

tax=tax_rate*subtotal

total=subtotal+tax

print()


print("price of item: ${}".format(price))

print("Quantity: ",quantity)

print("Tax rate: %{}".format(tax_rate*100))


print()


print(f"Subtotal: ${subtotal:.2f}")
print(f"Tax: ${tax:.2f}")
print(f"Total: ${total:.2f}")

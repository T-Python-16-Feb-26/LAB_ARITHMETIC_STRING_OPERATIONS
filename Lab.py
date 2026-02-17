price,quantity,tax_rate = 2.99 , 3 , 7.5
subtotal = price * quantity
tax = subtotal * tax_rate/100
total = subtotal + tax
print("Price of item : "'$'+str(price))
print("Quantity : "+str(quantity))
print("Tax rate : "+str(tax_rate)+"%")
print("\nSubtotal: $"+str(round(subtotal,2)))
print("Tax: $"+str(round(tax,2)))
print("Total: $"+str(round(total,2)))


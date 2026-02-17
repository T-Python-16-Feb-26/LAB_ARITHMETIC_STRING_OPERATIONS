# used input() to get the item cost from the cashier
# This section handles getting input values from the cashier (item price and quantity)
price = float(input("Enter the cost of the item: "))
quantity =int(input("Enter quantity: "))

# fixed tax rate to be used later assigned directly instead of using input()
tax_rate =  0.075

# Calculation section: compute subtotal, tax, and total
subtotal = price * quantity
tax = subtotal * tax_rate
total = subtotal + tax

# Output section: display item price, quantity, tax rate, subtotal, tax, and total
print(f"Price of item: ${price:.2f}")
print(f"Quantity: {quantity}")
print(f"Tax rate: {tax_rate*100:.1f}%\n")  

print(f"Subtotal: ${subtotal:.2f}")
print(f"Tax: ${tax:.2f}")
print(f"Total: ${total:.2f}")
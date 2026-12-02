# vaariables to store static information using appropriate data types



store_name = "r3 Store"
tax_rates =  0.08
free_bag_limit = 3
is_store_open = True

#part 2
first_name = input("Enter your first name ")
item_price = float(input("Enter THe price of the item "))
quantity = int(input("Enter the quantity of the item "))
member_status = input ("is customer a loyalty member? (yes/no) ")

#part 3
subtotal = item_price * quantity
tax_amount = subtotal * tax_rates
total_cost = subtotal + tax_amount

#part 4
gets_free_bag = quantity >= free_bag_limit
is_member = member_status.lower() == "yes"
gets_discount = is_member and subtotal > 20.0

#part 5

final_total = total_cost - (5.0 *gets_discount)

#print reciept
print( f"Store Name: {store_name}")
print( f"First Name: {first_name}")     
print( f"Item Price: ${item_price:.2f}")
print( f"Quantity: {quantity}")
print( f"Subtotal: ${subtotal:.2f}")
print( f"Tax Amount: ${tax_amount:.2f}")
print( f"Total Cost: ${total_cost:.2f}")
print( f"Gets Free Bag: {gets_free_bag}")
print( f"Is Member: {is_member}")
print( f"Gets Discount: {gets_discount}")
print( f"Final Total: ${final_total:.2f}")

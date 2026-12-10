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


print( f"Store Name: {store_name}"
      f"First Name: {first_name}"
      f"Item Price: ${item_price:.2f}"
      f"Quantity: {quantity}"
      f"Subtotal: ${subtotal:.2f}"
      f"Tax Amount: ${tax_amount:.2f}"        
      f"Total Cost: ${total_cost:.2f}"
      f"Final Total: ${final_total:.2f}"
      
      )
#part 6
#arithmetic and multi op expressions

cash_tendered = float(input("Enter cash amount:"))

is_payment_enough = cash_tendered >= final_total

change_due = cash_tendered - final_total

print(f"Final Total: ${final_total:.2f}")

if is_payment_enough:
    print(f"Change Due: ${change_due:.2f}")
else:
    print("Insufficient funds")

#part 7
#inventory update and store status check

starting_stock = int(50)
remaining_stock = starting_stock - quantity
needs_restock = True if remaining_stock < 10 else False

ready_for_next_customer = is_store_open and not needs_restock

print(f"Remaining Stock: {remaining_stock}")
print(f"Needs Restock: {needs_restock}")
print(f"Ready for Next Customer: {ready_for_next_customer}")

#part 8
#oop
class Restaurant :
     def __init__ (self):
             
             self.menu_items = []
             self.book_table = []
             self.customer_orders = []

             def add_menu_item(self, item):
                 self.menu_items.append(item)

            def book_table(self, table_number):
                 self.book_table.append(table_number)

            def customer_order(self, order):
                 self.customer_orders.append(order)


      

    def add_item_to_menu(self, item, price):
        self.menu_items[item] = price
        print(f"{item} added to the menu.")

    def book_tables(self, customer_name, table_number):
        reservation = {
            "customer": customer_name,
            "table": table_number
        }
        self.book_table.append(reservation)
        print(f"Table {table_number} booked for {customer_name}.")

    def customer_order(self, customer_name, order):
        customer_order = {
            "customer": customer_name,
            "order": order
        }
        self.customer_orders.append(customer_order)
        print(f"Order received from {customer_name}.")

    
    def print_menu(self):
        print
        ("\n--- RESTAURANT MENU ---")
        for item, price in self.menu_items.items():
            print(f"{item}: Ksh {price}")

    def print_reservations(self):
        print("\n--- TABLE RESERVATIONS ---")
        for reservation in self.book_table:
            print(reservation)

    def print_orders(self):
        print("\n--- CUSTOMER ORDERS ---")
        for order in self.customer_orders:
            print(order)


# Create restaurant object
restaurant = Restaurant()

# Add menu items
restaurant.add_item_to_menu("Pizza", 800)
restaurant.add_item_to_menu("Burger", 500)
restaurant.add_item_to_menu("Chicken", 650)
restaurant.add_item_to_menu("Juice", 150)

# Make reservations
restaurant.book_tables("Den", 1)
restaurant.book_tables("Alice", 2)

#  customer orders
restaurant.customer_order("Den", ["Pizza", "Juice"])
restaurant.customer_order("Alice", ["Burger", "Chicken"])

# Display information
restaurant.print_menu()
restaurant.print_reservations()
restaurant.print_orders()

     


# Menu dictionary containing item numbers, names, and prices
menu = {
  1: {"name": 'espresso', "price": 1.99},
  2: {"name": 'coffee', "price": 2.50},
  3: {"name": 'cake', "price": 2.79},
  4: {"name": 'soup', "price": 4.50},
  5: {"name": 'sandwich', "price": 4.99}
}

# Calculate the subtotal of all ordered items
def calculate_subtotal(order):
  print('Calculating bill subtotal...')

  # Initialize subtotal
  subtotal = 0

  # Loop through each item and add its price
  for item in order:
    subtotal += item["price"]

  # Return subtotal rounded to 2 decimal places
  return round(subtotal, 2)

# Calculate 15% tax based on the subtotal
def calculate_tax(subtotal):
  print('Calculating tax from subtotal...')

  # Calculate 15% tax
  tax = subtotal * 0.15

  # Return tax rounded to 2 decimal places
  return round(tax, 2)

# Generate an order summary and calculate the final bill
def summarize_order(order):

  # Display the ordered items
  print_order(order)

  # Calculate subtotal and tax
  subtotal = calculate_subtotal(order)
  tax = calculate_tax(subtotal)

  # Calculate the final total including tax
  total = round(subtotal + tax, 2)

  # Extract item names into a list
  names = [item["name"] for item in order]

  # Return the item names and total as a tuple
  return names, total

# Print the items in the customer's order
def print_order(order):

  # Display the number of ordered items
  print('You have ordered ' + str(len(order)) + ' items')

  # Extract and display item names
  items = [item["name"] for item in order]
  print(items)

  return order

# Display all available menu items
def display_menu():
  print("------- Menu -------")

  # Loop through the menu and display each item
  for selection in menu:
    print(f"{selection}. {menu[selection]['name'] : <9} | {menu[selection]['price'] : >5}")

  print()

# Ask the customer to select three menu items
def take_order():
  display_menu()

  # Initialize an empty list for the order
  order = []
  count = 1

  # Collect three menu selections
  for i in range(3):
    item = input(
      'Select menu item number ' + str(count) + ' (from 1 to 5): '
    )

    count += 1

    # Add the selected menu item to the order
    order.append(menu[int(item)])

  return order

# Main function that runs the ordering system
def main():

  # Get the customer's order
  order = take_order()

  # Calculate and display the subtotal
  subtotal = calculate_subtotal(order)
  print("Subtotal for the order is: " + str(subtotal))

  # Calculate and display the tax
  tax = calculate_tax(subtotal)
  print("Tax for the order is: " + str(tax))

  # Generate and display the final order summary
  names, total = summarize_order(order)
  print(f"Order summary: Items: {names}, Total: {total}")

# Run the main function when this file is executed
if __name__ == "__main__":
  main()

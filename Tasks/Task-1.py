#Task for 11/2/26

#Task Name: Shopping Cart Management Using Python Lists

#//Description:
#The task is to create a simple shopping cart program using Python lists. The program should allow the user to:

# 1.Add items to the shopping cart.
# 2.Remove an item from the shopping cart.
# 3.Print all items in the cart.
# 4.Print the total number of items currently in the cart.

# This task helps in understanding Python lists, basic list operations (append, remove, len), and simple user interactions.

#// Question:
# Write a Python program that simulates a shopping cart using a list. Implement the following features:

# 1.Add items to the cart.
# 2.Remove a specified item from the cart.
# 3.Display all items in the cart.
# 4.Display the total number of items in the cart.

# Shopping Cart Program

# Initialize an empty shopping cart
shopping_cart = []

# Function to add an item
def add_item(item):
    shopping_cart.append(item)
    print(f"'{item}' has been added to the cart.")

# Function to remove an item
def remove_item(item):
    if item in shopping_cart:
        shopping_cart.remove(item)
        print(f"'{item}' has been removed from the cart.")
    else:
        print(f"'{item}' not found in the cart.")

# Function to show all items
def show_cart():
    if shopping_cart:
        print("Items in your cart:")
        for i, item in enumerate(shopping_cart, start=1):
            print(f"{i}. {item}")
    else:
        print("Your cart is empty.")

# Function to show total number of items
def total_items():
    print(f"Total items in the cart: {len(shopping_cart)}")

# --- Example Usage ---

# Adding items
add_item("Apple")
add_item("Banana")
add_item("Milk")

# Showing cart
show_cart()

# Removing an item
remove_item("Banana")

# Showing updated cart
show_cart()

# Showing total items
total_items()
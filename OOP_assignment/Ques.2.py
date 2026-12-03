# Q2. Shopping Cart (Class and Object)
# Create Product (name, price, stock) and Cart classes.
# - Methods in Cart: add_item(), remove_item(), get_total(),
# show_bill().
# - Reduce stock when an item is added.
# - Don't allow a quantity greater than the available stock.



# class Product:

#     # Constructor to store product details
#     def __init__(self, name, price, stock):
#         self.name = name
#         self.price = price
#         self.stock = stock


# class Cart:

#     def __init__(self):
#         # Dictionary stores products and their quantities
#         self.items = {}

#     # Method to add a product
#     def add_item(self, product, quantity):

#         # Check whether quantity is valid
#         if quantity <= 0:
#             print("Quantity must be positive.")

#         # Check available stock
#         elif quantity > product.stock:
#             print("Not enough stock available.")

#         else:
#             # Reduce product stock
#             product.stock = product.stock - quantity

#             # Add product and quantity to cart
#             if product in self.items:
#                 self.items[product] = self.items[product] + quantity
#             else:
#                 self.items[product] = quantity

#             print(product.name, "added to cart.")

#     # Method to remove a product
#     def remove_item(self, product):

#         if product in self.items:

#             # Return removed quantity to stock
#             product.stock = product.stock + self.items[product]

#             # Remove product from cart
#             del self.items[product]

#             print(product.name, "removed from cart.")

#         else:
#             print("Product not found in cart.")

#     # Calculate total bill
#     def get_total(self):
#         total = 0

#         for product, quantity in self.items.items():
#             total = total + product.price * quantity

#         return total

#     # Display shopping bill
#     def show_bill(self):
#         print("\n----- SHOPPING BILL -----")

#         for product, quantity in self.items.items():
#             amount = product.price * quantity
#             print(product.name, "x", quantity, "=", amount)

#         print("Total Amount:", self.get_total())


# # Creating products
# p1 = Product("Laptop", 50000, 5)
# p2 = Product("Mouse", 500, 10)

# # Creating cart
# cart = Cart()

# # Adding products
# cart.add_item(p1, 1)
# cart.add_item(p2, 2)

# # Display bill
# cart.show_bill()

# # Remove a product
# cart.remove_item(p2)

# # Display updated bill
# cart.show_bill()


class Product:

    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock


class Cart:

    def __init__(self):
        self.items = {}

    def add_item(self, product, quantity):

        if quantity <= 0:
            print("Invalid quantity.")

        elif quantity > product.stock:
            print("Not enough stock.")

        else:
            product.stock -= quantity

            if product in self.items:
                self.items[product] += quantity
            else:
                self.items[product] = quantity

            print("Product added successfully.")

    def remove_item(self, product):

        if product in self.items:
            product.stock += self.items[product]
            del self.items[product]
            print("Product removed.")

        else:
            print("Product not found.")

    def get_total(self):
        total = 0

        for product, quantity in self.items.items():
            total += product.price * quantity

        return total

    def show_bill(self):
        print("\n----- BILL -----")

        for product, quantity in self.items.items():
            print(product.name, "x", quantity, "=", product.price * quantity)

        print("Total:", self.get_total())


# Taking product details from user
products = []

n = int(input("How many products do you want to add? "))

for i in range(n):
    print("\nProduct", i + 1)

    name = input("Enter product name: ")
    price = float(input("Enter product price: "))
    stock = int(input("Enter available stock: "))

    products.append(Product(name, price, stock))


cart = Cart()

while True:

    print("\n1. Add Item")
    print("2. Remove Item")
    print("3. Show Bill")
    print("4. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:

        name = input("Enter product name: ")

        # Search for product by name
        for product in products:
            if product.name.lower() == name.lower():
                quantity = int(input("Enter quantity: "))
                cart.add_item(product, quantity)
                break
        else:
            print("Product not found.")

    elif choice == 2:

        name = input("Enter product name: ")

        for product in products:
            if product.name.lower() == name.lower() and product in cart.items:
                cart.remove_item(product)
                break
        else:
            print("Product not found in cart.")

    elif choice == 3:
        cart.show_bill()

    elif choice == 4:
        break

    else:
        print("Invalid choice.")


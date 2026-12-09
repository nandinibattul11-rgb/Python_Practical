#Q3 Online Shopping Order Management System
import threading
#Creating a Class named Order
class Order:
    def __init__(self, order_id, product_name, quantity, available_stock):
        self.order_id = order_id
        self.product_name = product_name
        self.quantity = quantity
        self.available_stock = available_stock
#Creating the Methods
    def place_order(self):
#Handlingb the Exceptions
        try:
            if not self.order_id.isdigit():
                raise ValueError("Invalid Order ID")
            elif self.quantity <= 0:
                raise ValueError("Quantity Should be Greater Than 0")
            elif self.quantity > self.available_stock:
                raise ValueError("Insufficient Stock")

        except ValueError as e:
            print("Error:", e)

        else:
            print("\nOrder Placed Successfully")
            self.available_stock = self.available_stock - self.quantity

        finally:
            print("Order Processing Completed")

    def update_stock(self):
        print("\nStock Update Process")
        print("Updated Stock:", self.available_stock)
#Displaying The Order Details
    def display_order(self):
        print("\n--- Order Details ---")
        print("Order ID:", self.order_id)
        print("Product Name:", self.product_name)
        print("Quantity:", self.quantity)
        print("Available Stock:", self.available_stock)


try:
    order_id = input("Enter Order ID: ")
    product_name = input("Enter Product Name: ")
    quantity = int(input("Enter Quantity: "))
    available_stock = int(input("Enter Available Stock: "))

    o1 = Order(order_id, product_name, quantity, available_stock)
#Created Two Threads
    t1 = threading.Thread(target=o1.place_order)
    t2 = threading.Thread(target=o1.update_stock)

    t1.start()
    t1.join()

    t2.start()
    t2.join()

    o1.display_order()

except ValueError as e:
    print("Invalid Input:", e)
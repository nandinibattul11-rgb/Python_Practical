#Q1. Movie Ticket Booking System
#Accepting Details From The User
try:
    cust_name = input("Enter Customer Name: ")
    no_of_ticket = int(input("Enter Number of Tickets: "))
    ticket_price = float(input("Enter Ticket Price: "))
    #Handling The Errors
    if cust_name.strip() == "":
        raise ValueError("Customer Name Cannot be Empty")
    elif no_of_ticket <= 0:
        raise ValueError("Number of Tickets Should be Greater Than 0")
    elif ticket_price <= 0:
        raise ValueError("Ticket Price Should be Greater Than 0")
    else:
 #Displaying Total Cost
        total = no_of_ticket * ticket_price
    print("\n--- Movie Ticket Booking Details ---")
    print("Customer Name:", cust_name)
    print("Number of Tickets:", no_of_ticket)
    print("Ticket Price:", ticket_price)
    print("Total Ticket Cost:", total)
except ValueError as e:
 print("Error:", e)
finally:
 print("Movie Ticket Booking Completed")

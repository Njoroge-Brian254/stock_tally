class Customers:#creates a class called Customers 
    def __init__(self, customer_id, order_number, quantity):#acts as a constructor
        self.customer_id = customer_id #stores the customer ID in the object
        self.order_number = order_number #stores the order number in the object
        self.quantity = quantity #stores the quantity in the object

    def show_customer(self):#Creates a method to display customer details
        print("Customer ID:", self.customer_id) #displays the customer ID
        print("Order Number:", self.order_number) #displays the order number
        print("Quantity Bought:", self.quantity) #displays the quantity bought by the customer


customer_list = [] #creates an empty list to store customer objects
stock_count = 1000 #initial stock

while True: #creates an infinite loop
    print("\n1. Add Customer")
    print("2. Show Customer Details")
    print("3. Show Remaining Stock")
    print("4. Exit")

    choice = input("Enter your choice: ") #give user a choice to select an option

    if choice == '1':
        customer_id = input("Enter Customer ID: ")#reads the customer ID from the user
        order_number = input("Enter Order Number: ")#reads the order number from the user
        quantity = int(input("Enter Quantity Bought: "))

        # Check if enough stock is available
        if quantity > stock_count:
            print("Insufficient stock!")
        else:
            stock_count -= quantity #decreases the stock count by the quantity bought by the customer

            customer = Customers(customer_id, order_number, quantity) #creates a new customer object with the provided details
            customer_list.append(customer) #adds the customer object to the customer_list

            print("Customer added successfully.")

    elif choice == '2':
        if len(customer_list) == 0: #checks if the customer_list is empty
            print("No customer details available.")
        else:
            for customer in customer_list: #iterates through the customer_list and displays the details of each customer
                customer.show_customer()

    elif choice == '3':
        print("Remaining Stock:", stock_count)

    elif choice == '4':
        print("Thank you.")
        break #exits the loop and ends the program

    else:
        print("Invalid choice. Please try again.")
          




    
    
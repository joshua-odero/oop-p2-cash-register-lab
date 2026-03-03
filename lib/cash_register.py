#!/usr/bin/env python3

class CashRegister:
    
    #Initialize object instance attributes
    def __init__(self,discount=0,total=0):
        self.discount = discount
        self.total = total
        self.items =[]
        self.previous_transactions =[]

    #Ensure DISCOUNT is an integer
    #use @property decorator to control discount property
    @property
    def discount(self):
        return self._discount
    
    @discount.setter
    def discount(self, discount_input):
        if isinstance(discount_input,int) and 0 <= discount_input <= 100:
            self._discount = discount_input
        else:
            print("Not valid discount")
            self._discount = 0
    
    #Create add_item method to:
    #1. Add price to total
    #2. Add items to the items array
    #3. Add an object to the previous transactions with the item,price and quantity
    def add_item(self, item, price, quantity=1):
        self.total = self.total + (price * quantity)
        
        #Define the object to add to previous transactions
        new_transaction = {
            "item":item,
            "price": price,
            "quantity": quantity
        }

        #Add an object to the previous transactions
        self.previous_transactions.append(new_transaction)

        #Access the name of the item of the new transaction
        new_transaction_name = new_transaction["item"]

        #Access the number of items of the new transaction
        new_transaction_quantity = new_transaction["quantity"]

        #Control variable. Loop startinh from 1
        x = 1

        #Add the item to list of items. Loop from 1
        while x <= new_transaction_quantity:
            self.items.append(new_transaction_name)
            x = x + 1

        return self.items
    
    #Create apply_discount method to:
    #1. Apply discount as percentage off from total.
    #2. Remove the last item of previous_transaction from array.
    #3. If there no transactions in the previous_transaction array print “There is no discount to apply.
    def apply_discount(self):
        if len(self.previous_transactions) == 0 or self.discount == 0:
            print(f"There is no discount to apply.")
        else:
            discount = (self.discount/100) * self.total
            self.total = int(self.total - discount)
            print(f"After the discount, the total comes to ${self.total}.")
        
    #Create void_last_transaction method to:    
    #1. Remove the last item of previous_transaction from the array.
    #2. If no transactions are in the array, print “There is no transaction to void.”
    def void_last_transaction(self):
        if len(self.previous_transactions) == 0:
            print(f"There is no discount to apply.")
        else:
            #Find the last previous transaction
            last_previous_transaction = self.previous_transactions[-1]

            #Find the total of the previous transaction
            last_total = last_previous_transaction["price"] * last_previous_transaction["quantity"]

            #Remove the last transaction from the list
            self.previous_transactions.pop()

            #Decrement the total by the last total as well
            self.total = self.total - last_total

            return self.total

#Test cases
""" reg = CashRegister(discount=10)
print(reg.add_item("barsoap", 50, 1))
print(reg.add_item("milk", 30, 1))
print(reg.add_item("eggs", 15, 3))
print(reg.void_last_transaction())

print(reg.apply_discount()) """

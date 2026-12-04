shopping_cart = []
prices = []

while True:
    print("Please select one of the following:")
    print("1. Add item")
    print("2. View cart")
    print("3. Remove item")
    print("4. Compute total")
    print("5. QUit")

    choice = input("Please enter an action:")
    
    if choice == "1":
        item = input("What item would you like to add: ")
        price = float(input(f"What is the price of '{item}'?"))
        shopping_cart.append(item)
        prices.append(price)
        print(f"{item} has been added to the cart.")
    elif choice =="2":
        print("The contents of the shopping cart are:")
        for i in range(len(shopping_cart)):
            print(f"{i + 1}. {shopping_cart[i]} - ${prices[i]:.2f}")
    elif choice == "3":
        print("The contents of the shopping cart are:")
        for i in range(len(shopping_cart)):
            print(i + 1, shopping_cart[i])
            
        item_number = int(input("Which item would you like to remove? "))
        index = item_number - 1
            
        if index >= 0 and index < len(shopping_cart):
                shopping_cart.pop(index)
                prices.pop(index)
                print("Item removed.")
        else:
                print("Sorry, that is not a valid item number.")
    elif choice =="4":
        total = 0

        for price in prices:
            total = total + price

        print ("The total price of the items in the shopping cart is:")
        print(f"${total:.2f}")
        
    elif choice == "5":
        print("Thank you. Goodbye.")
        break
        


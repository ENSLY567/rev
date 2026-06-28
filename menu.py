def bill():
    menu = ["Burger", "Pizza", "French Fries", "Sandwich", "Juice", "Ice Cream"]

    price = [120, 250, 100, 150, 60, 80]

    total = 0

    while True:
        
        print("\n🍽️ WELCOME TO YUMMY CAFE 🍽️")
        print("------------------------------")
        print("1. Burger        - ₹120")
        print("2. Pizza         - ₹250")
        print("3. French Fries  - ₹100")
        print("4. Sandwich      - ₹150")
        print("5. Juice         - ₹60")
        print("6. Ice Cream     - ₹80")
        print("7. Exit and Print Bill")
        print("------------------------------")

        choice=int(input("Enter your choice(1-7) :"))
        if choice == 7:
            break
        
        quantity=int(input("Enter the quantity: "))
        total =total +price[choice-1]* quantity

    print("**************************************************************************************************")
    print("Total Amount=₹", total)
    print("Thank You For Visiting!")
    print("*********************************************************************************************")


bill()
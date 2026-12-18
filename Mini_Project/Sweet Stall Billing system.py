def menu():
    menu = ["Billing","Stock Checking","Stock Updation","Exit"]
    print("")
    print("-"*100)
    print("MAIN MENU")
    print("-"*100)
    for i in range(len(menu)):
        print(f"{i+1}. {menu[i]}")
    print("-"*100)
    print("")
    def menu_1():
        menu_choose = int(input("Enter the Menu Number = "))
        if menu_choose == 1:
            Billing()
        if menu_choose == 2:
            display_stock()
        if menu_choose == 3:
            Stock_Updation()
        if menu_choose == 4:
            exit_program()
        else:
            print("Invalid Entry")
            menu_1()
    menu_1()        
        

def back():
    # numbers = [1,2,3,4,5,6,7,8,9,0]
    print()
    back_1 = input("Press any number to Menu option = ")
    if back_1.isdigit() == True:
        menu()
    else:
        print("Invalid Input Enter Number")
        back()
    
def exit_program():
    choise = input("Do you want to Exit = ")
    lower_choise = choise.lower() and choise.strip()
    if lower_choise == "yes":
        print("Thank You")
        exit()
    if lower_choise == "no":
        menu()
    else:
        print("Invalid Input")
        exit_program()    

def main():
    username_stored = "Justin"
    password_stored = "admin@123"
    while True:
        username = input("Enter the Username = ")
        password = input("Enter the Password = ")
        if username == username_stored and password == password_stored:
            print("Login Successfully")
            print("Hello",username)
            menu()
            break
        elif username != username_stored:
            print("Invalid Username")
        elif password_stored != password:
            print("Invalid Password")

sweets = {
        1:("Laddoo",800),
        2:("Jangiri",640),
        3:("Mysore Pak",740),
        4:("Badhusha",640),
        5:("Kaju Katli",1200),
        6:("Bhadam Roll",1000),
        7:("Halwa",640),
        8:("Milk Sweets",720),
        9:("Bengal Sweets",720),
        10:("Savorits",420),
        11:("Special Savorits",460)
    }

sweets_stocks = {
        "Laddoo":1500,
        "Jangiri":1500,
        "Mysore Pak":1500,
        "Badhusha":1500,
        "Kaju Katli":1200,
        "Bhadam Roll":1500,
        "Halwa":1500,
        "Milk Sweets":1500,
        "Bengal Sweets":1500,
        "Savorits":1500,
        "Special Savorits":1500,

}
     
def display_stock():
    print("-"*100)
    print("STOCK DETAILS")
    print("-"*100)
    print(f"{'Sweets':<20}{'Remaing Quantity':>5}")
    print()
    for sweet_name,stock_remain in sweets_stocks.items():
        quantity = f"{stock_remain/1000:.1f} Kg"
        print(f"{sweet_name:<20}-{quantity:>5}")
    back()

def Stock_Updation():

    def stock_updation_menu():
        menu_number = [0,1,2,3,4,5,6,7,8,9]
        menu_1 = ["Main Menu","Add Item","Remove Item","Edit Item","Edit Quantity"]
        print(f"-"*25)
        print(f"Number \t\t Menu")
        for i in range(len(menu_1)):
            print(f"{menu_number[i]} \t\t {menu_1[i]}")
        print(f"-"*25)
    
        menu_choise = int(input("Enter the Menu Number = "))
        if menu_choise == 1:
            add_item()
        elif menu_choise == 0:
            menu()
        elif menu_choise == 2:
            remove_item()
        elif menu_choise == 3:
            edit_item()
    def display():
        print(f"|\t{'Sweets':<20}")
        print("-"*60)
        for key, value in sweets.items():
            print(f"|\t{key} - {value[0]:<18}")
        print("0. To complete Updation")

    def display_sweets_1():
        print("Sweets Menu")
        print(f"|\t{'Sweets':<20}\t")
        print("-"*60)
        for key, value in sweets.items():
            print(f"|\t{key} - {value[0]:<18}\t |")
        print("0. To Finish The Selection")

    def display_sweets_2():
        print("Sweets Menu and Their price for per KG")
        print(f"|\t{'Sweets':<20}\t   {'Price':>10}\t")
        print("-"*60)
        for key, value in sweets.items():
            print(f"|\t{key} - {value[0]:<18}\t |{value[1]:>10} \t|")
        print("0. To Finish The Selection")

    def add_item():
        
        def next_item():
            next = input("Do you want to add another item ? = ").lower().strip()
            if next == "yes":
                add_item_1()
            elif next == "no":
                stock_updation_menu()
            else:
                print("Invalid Input")
                next_item()

        def add_item_1():    
            while True:
                item_name_input = input("Enter the Item Name = ")
                item_name = item_name_input.title()
                item_price = int(input("Enter the price = ₹"))
                item_quantity = int(input("Enter the Available Quantity in KG = "))
                item_quantity_1 = item_quantity * 1000
                item_code = len(sweets) + 1
                # sweets_stocks.update({item_name:item_quantity_1})
                print("-" * 60)
                # sweets.update({item_code:(item_name,item_price)})
                print("-" * 60)
                print(" ITEM TO ADDED")
                print("-" * 60)
                print(f"Sweet code       : {item_code}")
                print(f"Sweet Name       : {item_name}")
                print(f"Price            : ₹{item_price}")
                print(f"Available Stock  : {item_quantity} Kg")
                print("-" * 60)

                def confrimation():
                    confrimation_1 = input("Enter OK to add the item = ").lower().strip()
                    if confrimation_1 == "ok":
                        sweets.update({item_code:(item_name,item_price)})
                        sweets_stocks.update({item_name:item_quantity_1})
                        print("-" * 60)
                        print(" ITEM ADDED SUCCESSFULLY!")
                        print("-" * 60)
                        print(f"Sweet code       : {item_code}")
                        print(f"Sweet Name       : {item_name}")
                        print(f"Price            : ₹{item_price}")
                        print(f"Available Stock  : {item_quantity} Kg")
                        print("-" * 60)
                        # next_item()
                    elif confrimation_1 == "no":
                        add_item()
                    else:
                        print("Ivalid Input")
                        confrimation()
                    next_item()

                confrimation()
        add_item_1()  

    def edit_item():
        display_sweets_2()
        a = int(input("Select the Sweet = "))
        old_name = sweets[a][0]
        old_price = sweets[a][1]
        b = ["Name","Price","Both","Back"]
        for i,j in enumerate(b,start =1):
            print(i,j)
        c = int(input("Select What to edit = "))
        if c ==1:
            d = input("Enter the New Name = ")
            sweets[a] = (d,old_price)
            back()
        elif c == 2:
            e = int(input("Enter the New Price per KG = ₹"))
            sweets[a] = (old_name,e)
        elif c == 3:
            f = input("Enter the New Name = ")
            g = int(input("Enter the New Price per KG = ₹"))
            sweets[a] = (f,g)
        elif c == 4:
            back()

    def remove_item():
        display_sweets_1()
        try:
            sweet_number = int(input("Enter the sweet number"))
            sweet_name = sweets[sweet_number][0]
            sweets.pop(sweet_number)
            sweets_stocks.pop(sweet_name)
            print(f"{sweet_name} removed succesfullt")
            back()
        except ValueError:
            print("Invalid Input")
            remove_item()

    def quantity_updation():
        while True:
            display()
            choise = input("Select the Sweet Number = ")
            if choise == 0:
                break
            if choise in sweets:
                quantity = int(input("Enter the additional Quantity in KG = "))
                quantity_1 = quantity*1000
                if quantity <= 0:
                    print("Quantity can not be zero")

            name = sweets[choise][0]
            sweets_stocks[name] += quantity_1

            print("-" * 60)
            print("STOCK UPDATED SUCCESSFULLY!")
            print("-" * 60)
            print(f"Sweet Name       : {name}")
            print(f"Added Quantity   : {quantity} Kg")
            print(f"Available Stock  : {sweets_stocks[name]/1000} Kg")
            print("-" * 60)


    stock_updation_menu()

def Billing():
    total = 0
    item  = []

    def recipt():
            #GST
            gst = (total*2.5)/100
            
            #Discounts
            if total >= 2000:
                discount = 10
            elif total >= 1000:
                discount = 5
            else:
                discount = 0
            dis = (discount*total)/100
    
            print("-"*100)
            print("                SWEET STALL")
            print("-"*100)
    
            print(f"S.No  Items           price      quantity     amount")
            print()
            for a,(i,j,k,l) in enumerate(item, start = 1):
                print(f"{a}.    {i:<12}    {j:<3}        {k:<4}     {l}")
            print("-"*100)
            print("SUB TOTAL",total)
            print("SGST 2% =",gst)
            print("CGST 2% =",gst)
            print("Discount =",dis)
            print("GRAND TOTAL =",(total+(gst+gst)-dis))
            print("-"*100)

    def display():
        print("Sweets Menu and Their price for per KG")
        print(f"|\t{'Sweets':<20}\t   {'Price':>10}\t")
        print("-"*60)
        for key, value in sweets.items():
            print(f"|\t{key} - {value[0]:<18}\t |{value[1]:>10} \t|")
        print("0. To Finish The Selection")

    display()
    # Billing Loop
    while True:
        try:
            choise = int(input("Choose the Menu number = "))
        except ValueError:
            print("Invalid Data")
            continue
        if choise == 0:
            recipt()
            try:
                confrimation = int(input("Enter 0 to Confrim the Bill or 1 to coutinue shopping = "))
                if confrimation == 0:
                    break
                else:
                    display()
                    continue
            except ValueError:
                print("Invalid Entry")
                continue

        name,price = sweets[choise]

        if choise in sweets:
            quantity_input = int(input("Enter the quantity in GRAMS :- "))
            quantity = quantity_input - (quantity_input % 10)
            if quantity_input >= sweets_stocks[name]:
                print(quantity_input,"Grams not available in stock")
                continue
            if quantity <= 10:
                print("Quantity should be more than 10 grams")
                continue
        else:
            print("Ivalid Sweets")
            print("No sweets at Menu no = ",choise)
            continue
        # name,price = sweets[choise]
        amount = round(price * (quantity/1000))
        total = total + amount
        quantity_unit = f"{quantity} gram"
        item.append((name,price,quantity_unit,amount))
        print(f"Item {name}.{quantity_unit} Added Succesfully")
    

    # quantity management
        sweets_stocks[name] -= quantity

    # Bill Print
    recipt()
    
    # #GST
    # gst = (total*2.5)/100
    
    # #Discounts

    # if total >= 2000:
    #     discount = 10
    # elif total >= 1000:
    #     discount = 5
    # else:
    #     discount = 0
    # dis = (discount*total)/100

    # # Bill Printing
    # print("-"*100)
    # print((f"{'SWEET STALL':^20}"))
    # print((f"{'Coustomer Bill':^20}"))
    # print("-"*100)
    # print(f"S.No  Items           price      quantity     amount")
    # print()
    # for a,(i,j,k,l) in enumerate(item, start = 1):
    #     print(f"{a}.    {i:<12}    {j:<3}        {k:<4}     {l}")
        
    # print("-"*100)
    # print("SUB TOTAL",total)
    # print("SGST 2% =",gst)
    # print("CGST 2% =",gst)
    # print("Discount =",dis)
    # print("GRAND TOTAL =",(total+(gst+gst)-dis))
    # print("-"*100)

    back()

# main()
menu()
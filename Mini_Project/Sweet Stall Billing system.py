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
        1:["Laddoo",800,1500],
        2:["Jangiri",640,1500],
        3:["Mysore Pak",740,1500],
        4:["Badhusha",640,1500],
        5:["Kaju Katli",1200,1500],
        6:["Bhadam Roll",1000,1500],
        7:["Halwa",640,1500],
        8:["Milk Sweets",720,1500],
        9:["Bengal Sweets",720,1500],
        10:["Savorits",420,1500],
        11:["Special Savorits",460,1500]
    }

# sweets_stocks = {
#         "Laddoo":1500,
#         "Jangiri":1500,
#         "Mysore Pak":1500,
#         "Badhusha":1500,
#         "Kaju Katli":1200,
#         "Bhadam Roll":1500,
#         "Halwa":1500,
#         "Milk Sweets":1500,
#         "Bengal Sweets":1500,
#         "Savorits":1500,
#         "Special Savorits":1500,

# }
     
def display_stock():
    print("-"*100)
    print("STOCK DETAILS")
    print("-"*100)
    print(f"{'Sweets':<20}{'Remaing Quantity':>5}")
    print()
    for sweet_name,stock_details in sweets.items():
        quantity = f"{stock_details[2]/1000:.1f} Kg"
        print(f"{stock_details[0]:<20}-{quantity:>5}")
    back()

def Stock_Updation():

    def stock_updation_menu():
        menu_number = [0,1,2,3,4,5,6,7,8,9]
        menu_1 = ["Main Menu","Add Item","Remove Item","Edit Item","Edit Quantity"]
        print(f"-"*25)
        print(f"Number \t\t Menu")
        print(f"-"*25)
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
        elif menu_choise == 4:
            quantity_updation()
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
        print("0. To Finish Editing")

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
                print()
                print()
                def confrimation():
                    confrimation_1 = input("Enter OK to add the item = ").lower().strip()
                    if confrimation_1 == "ok":
                        sweets.update({item_code:(item_name,item_price,item_quantity_1)})
                        # sweets_stocks.update({item_name:item_quantity_1})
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
                        print("Invalid Input")
                        confrimation()
                    next_item()

                confrimation()
        add_item_1()  

    def edit_item():
        display_sweets_2()
        try:
            a = int(input("Select the Sweet = "))
            old_name = sweets[a][0]
            old_price = sweets[a][1]
            old_quantity = sweets[a][2]
           
        except Exception:
            print("-"*50)
            print("-"*50)
            print("ERROR")
            print("-"*50)
            print("Invalid Input or number out of range")
            print("-"*50)
            # print("-"*50)
            edit_item()
        def edit_item_menu():
            print("-"*50)
            b = ["Name","Price","Both"]
            print(f"| Menu No |    Menu \t|")
            print("-"*50)
            for i,j in enumerate(b,start =1):
                print(f"|{i:>5}\t  -    {j:>3}\t|")
            print("-"*50)
            print()
            try:
                menu_choise_2 = int(input("Select the Choise = "))
                if menu_choise_2 == 1:
                    name_edit()
                elif menu_choise_2 == 2:
                    price_edit()
                elif menu_choise_2 == 3:
                    both_edit()
                else:
                    print("Invalid Input")
                    edit_item_menu()
            except Exception:
                print ("Invalid Input")
                edit_item_menu()
            
        def confrimation():
            confrim = input("Enter 'Yes' to Confrim the Changes or Enter 'No = ").lower().strip()
            if confrim == "yes":
                return
            if confrim == "no":
                edit_item()
            else:
                print("Invalid Input")
                confrimation()

        def name_edit():
            new_name = input("Enter the New Name = ").title().strip()
            print()
            print(f"Old Name = {old_name}")
            print(f"New Name = {new_name}")
            confrimation()
            sweets[a] = (new_name,old_price,old_quantity)
            print()
            print("-"*60)
            print("NAME CHANGED SUCCESSFULLY!")
            print()
            print(f"Name Changed successfully from {old_name} to {new_name}")
            print("-"*60)
            stock_updation_menu()

        def price_edit():
            new_price = int(input("Enter the New Price = "))
            print()
            print(f"Old price = {old_price}")
            print(f"New price = {new_price}")
            confrimation()
            sweets[a] = (old_name,new_price,old_quantity)
            print()
            print("-"*60)
            print(" PRICE CHANGED SUCCESSFULLY!")
            print()
            print(f"Price of {old_name} changed from {old_price} to {new_price}")
            print("-"*60)
            stock_updation_menu()

        def both_edit():
            new_name = input("Enter the New Name = ").title().strip()
            new_price = int(input("Enter the New Price = "))
            sweets[a] = (new_name,new_price,old_quantity)       
            confrimation()             
            print()
            print("-"*60)
            print("NAME AND PRICE CHANGED SUCCESSFULLY!")
            print("-"*60)
            print(f"OLD NAME = {old_name}")
            print(f"NEW NAME = {new_name}")
            print(f"OLD PRICE = {old_price}")
            print(f"NEW PRICE = {new_price}")
            print("-"*60)
            stock_updation_menu()

        edit_item_menu()

    def remove_item():
        display_sweets_1()
        try:
            sweet_number = int(input("Enter the sweet number"))
            sweet_name = sweets[sweet_number][0]
            sweets.pop(sweet_number)
            # sweets_stocks.pop(sweet_name)
            print(f"{sweet_name} removed succesfullt")
            back()
        except Exception as e:
            print("Invalid Input", e)
            remove_item()

    def quantity_updation():
        while True:
            display()
            choise = int(input("Select the Sweet Number = "))
            if choise == 0:
                stock_updation_menu()
            elif choise in sweets:
                quantity = int(input("Enter the additional Quantity in KG = "))
                quantity_1 = quantity*1000
                if quantity <= 0:
                    print("Quantity can not be zero")
                    continue
            else:
                print("Invalid Selection")
                quantity_updation()

            name = sweets[choise][0]
            sweets[choise] = (name,sweets[choise][1],sweets[choise][2]+quantity_1)

            print("-" * 60)
            print("STOCK UPDATED SUCCESSFULLY!")
            print("-" * 60)
            print(f"Sweet Name       : {name}")
            print(f"Added Quantity   : {quantity} Kg")
            print(f"Available Stock  : {sweets[choise][2]/1000} Kg")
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
        try:
            name,price,quantity_2 = sweets[choise]
        except KeyError:
            print("Invalid Selection or Number out of range")
            continue

        if choise in sweets:
            quantity_input = int(input("Enter the quantity in GRAMS :- "))
            quantity = quantity_input - (quantity_input % 10)
            if quantity_input >= sweets[choise][2]:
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
        sweets[choise][2] -= quantity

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
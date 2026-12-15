def menu():
    menu = ["Billing","Stock Checking","Stock Updation"]
    print("")
    print("-"*100)
    print("MAIN MENU")
    print("-"*100)
    for i in range(len(menu)):
        print(f"{i+1}. {menu[i]}")
    print("-"*100)
    print("")
    menu_choose = int(input("Enter the Menu Number = "))
    if menu_choose == 1:
        Billing()
    if menu_choose == 2:
        display_stock()
    if menu_choose == 3:
        Stock_Updation()

def back():
    # numbers = [1,2,3,4,5,6,7,8,9,0]
    print()
    back_1 = input("Press any number to Menu option = ")
    if back_1.isdigit() == True:
        menu()
    else:
        print("Invalid Input Enter Number")
        back()
    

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
        "Special Savorits":1500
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
    def display():
        print("Sweets Menu and Their price for per KG")
        print(f"|\t{'Sweets':<20}\t   {'Price':>10}\t")
        print("-"*60)
        for key, value in sweets.items():
            print(f"|\t{key} - {value[0]:<18}")
        print("0. To complete Updation")
    while True:
        display()
        choise = int(input("Select the Sweet Number = "))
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


    back()

    



def Billing():

    total = 0
    item  = []

    print("Sweets Menu and Their price for per KG")
    print(f"|\t{'Sweets':<20}\t   {'Price':>10}\t")
    print("-"*60)
    for key, value in sweets.items():
        print(f"|\t{key} - {value[0]:<18}\t |{value[1]:>10} \t|")
    print("0. To Finish The Selection")

    # Billing Loop
    while True:
        try:
            choise = int(input("Enter The Number of the sweet to select :- "))
        except ValueError:
            print("Invalid Data")
            continue
        if choise == 0:
            confrimation = int(input("Enter 0 to Generate a Bill or 1 to coutinue shopping = "))
            if confrimation == 0:
                break
            elif confrimation == 1:
                continue


        if choise in sweets:
            quantity_input = int(input("Enter the quantity in GRAMS :- "))
            quantity = quantity_input - (quantity_input % 10)
    
            if quantity <= 10:
                print("Quantity should be more than 10 grams")
                continue

        name,price = sweets[choise]
        amount = round(price * (quantity/1000))
        total = total + amount
        quantity_unit = f"{quantity} gram"
        item.append((name,price,quantity_unit,amount))
        print(f"Item {name}.{quantity_unit} Added Succesfully")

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

        # print("-"*100)
        # print("                SWEET STALL")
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


    # quantity management
        sweets_stocks[name] -= quantity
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

    # Bill Printing
    print("-"*100)
    print((f"{'SWEET STALL':^20}"))
    print((f"{'Coustomer Bill':^20}"))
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

    back()

# main()
menu()
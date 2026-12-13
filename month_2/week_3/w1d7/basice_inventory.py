from sql_baice_inventory import add_products, Show_products, search_product, Update_stock, Delete_product
from cvs_basic_inventory import write, read
from json_basic_inventory import manual_record, exit

def genereal_menu():
    print("============Inventory============")
    print("1. Products \n" \
        "2. Sales \n" \
        "3. Expenses \n" \
        "4. exit")

def Products_menu():
    while True:
        print("============Products============")
        print("1. Add product \n" \
            "2. View products \n"
            "3. Search product \n" \
            "4. Update stock \n" \
            "5. Delete product \n" \
            "6. Back")
        choose = input("choose 1/2/3/4/5/6: ")
        if choose == "1":
            add_products()
        elif choose == "2":
            Show_products()
        elif choose == "3":
            search_product()
        elif choose == "4":
            Update_stock()
        elif choose == "5":
            Delete_product()
        elif choose == "6":
            break

def Sales_menu():
    while True:
        print("============Sales============")
        print("1. Record a sale \n"
            "2. View sales\n" 
            "3. Back")
        choose = input("choose 1/2/3: ")
        if choose == "1":
            write()
        elif choose == "2":
            read()
        elif choose == "3":
            break

def Expenses_menu():
    while True:
        print("============Expensess============")
        print("1. Record an expense \n"
            "2. View expenses\n" 
            "3. Back")
        choose = input("choose 1/2/3: ")
        if choose == "1":
            manual_record()
        elif choose == "2":
            exit()
        elif choose == "3":
            break

def menu():
    while True:    
        print("============MENU============")
        genereal_menu()
        choose = input("choose 1/2/3/4: ")
        if choose == "1":
            Products_menu()
        elif choose == "2":
            Sales_menu()
        elif choose == "3":
            Expenses_menu()
        elif choose == "4":
            break
menu()
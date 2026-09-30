import json,sqlite3,csv
connect = sqlite3.connect("inventory_basic_back_end.db")
cursor = connect.cursor()
          
def read(name):
    load_product()
    with open("basic_inventory.csv", "r") as file:
        reader=csv.DictReader(file)
        for row in reader:
            print(f"{name} | {int(row["availalbe"])} | {int(row["input"])} | {int(row["total"])} | {int(row["sale"])} | {int(row["stock"])} ")
        save_products()
    return file

def save_products():
    with open("products.json","w") as file:
        loaded_product=json.load(file)
        json.dump(loaded_product, file, indent=2)
   
def load_product():
    cursor.execute("SELECT * FROM table")
    products = cursor.fetchall()
    for product in products:
        name = product[1]
        return name

def auto_recored(file):
    read()
    sell = 0
    reader=csv.DictReader(file)
    for row in reader:
        total_sell += int(row["availalbe"])*50
    return sell

def manual_record(file):
    read()
    reader=csv.DictReader(file)
    for row in reader:
        name = input("name of item: ")
        amount= input(int("amount: "))
        if name == row["name"]:
            amount = input(int("amount: "))
        return amount

def exit(sell,amount):
    while True:
        auto_recored()
        manual_record()
        print(f"total sell = {sell + amount}")
        save_products()
        choice = input("do u want to exit y/n")
        if choice == "y":
            break
        if choice == "n":
            pass
import csv,sqlite3
connect = sqlite3.connect("inventory_basic_back_end.db")
cursor = connect.cursor()
sales = []


with open("basic_inventory.csv","w") as file:
    salename = ["name","availalbe","inputs","total", "sale","stock"]
    writer=csv.DictWriter(file, salename)
    writer.writeheader()
    for sell in sales:
        writer.writerow(sell)

def write():
    name = input("Name: ")
    cursor.execute("""
        SELECT * FROM inventory
        WHERE name = ?""",(name,))
    product = cursor.fetchone()
    if product:
        print("your product is Found:")
        id, name, category, price, stock= product
        print(f"{id} | {name} | {category} | {price} | {stock}")
    else:
        print(f"{name} not found")
    with open("basic_inventory.csv", "r")  as file:
        reader=csv.DictReader(file)
        for row in reader:
            if row["availalbe"]:
                availalbe = row["availalbe"]
    with open("basic_inventory.csv", "a") as file:
        writer=csv.DictWriter(file, salename)
        inputs = int(input("input inputs: "))
        total = availalbe + inputs
        sale = int(input("input sale: "))
        stock = total - sale
        money = price * sale
        print(f"{id} | {name} | {availalbe} | {inputs} | {total} | {sale} | {stock} | {money} ")
        for sell in sales:
            writer.writerow(sell)

def find_product():
    name = input("Name: ")
    cursor.execute("""
        SELECT * FROM inventory
        WHERE name = ?""",(name,))
    product = cursor.fetchone()
    if product:
        print("your product is Found:")
        id, name, category, price, stock= product
        print(f"{id} | {name} | {category} | {price} | {stock}")
    else:
        print(f"{name} not found")
    return name, price


def read(name):
    find_product()
    with open("basic_inventory.csv", "r") as file:
        reader=csv.DictReader(file)
        for row in reader:
            print(f"{name} | {int(row["availalbe"])} | {int(row["inputs"])} | {int(row["total"])} | {int(row["sale"])} | {int(row["stock"])} ")
            

import flet as ft
from flet import ControlEvent
import sqlite3

#sqlite database connection
connect = sqlite3.connect("flet_cashier.db")
cursor = connect.cursor()

cursor.execute("""CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    price REAL NOT NULL
)""")
connect.commit()
def products_sql_flet_input(name: str, price: float):
    cursor.execute("""INSERT INTO products (name, price) VALUES (?, ?)""", (text_name_of_products.value, text_price_of_products.value))
    connect.commit()
    cursor.execute("SELECT * FROM products")
    datas = cursor.fetchall()
    print(f"{datas}")

def main(page: ft.Page):
    
    page.title = 'Cashier'
    page.theme_mode = ft.ThemeMode.LIGHT
    page.window.resizable = True
    page.padding = 20
    page.vertical_alignment = ft.MainAxisAlignment.START
    page.scroll=ft.ScrollMode.AUTO 

    number_of_items=ft.Value = ft.Text(value="0", text_align=ft.TextAlign.CENTER, width=100)
    price_of_items=ft.Value = ft.Text(value="0", text_align=ft.TextAlign.CENTER, width=100)
    tax_of_items=ft.Value = ft.Text(value="0", text_align=ft.TextAlign.CENTER, width=100)
    price=99.99

    New_buttons = []

    #alert_dialogs
    def add_button_page(e: ControlEvent):
            page.title = 'add products'
            page.theme_mode = ft.ThemeMode.LIGHT
            page.padding = 20
            page.vertical_alignment = ft.MainAxisAlignment.CENTER

            #the_main_logic_for_the_alert_dialogs
            def back_logic(e: ControlEvent):
                                page.clean()
                                ft.run(main)

            def finish_adding(e: ControlEvent):
                if all([text_name_of_products.value,text_price_of_products.value]):
                    button_add.disabled=False
                else:
                    button_add.disabled=True
                page.update()

            def adding_finshed(e: ControlEvent):
                                print("Product: ", text_name_of_products.value)
                                print("Price: ", text_price_of_products.value)
                                products_sql_flet_input()
                                add_product_alertdialog.open = False

            def new_buttons(e: ControlEvent):
                if text_name_of_products.value != new_buttons:
                      new_resuable_button = ft.Button(
                                                  content=ft.Column([
                                                      ft.Image(src="https://www.bing.com/th/id/OGC.121b6cf5f3c24410a98cecaf5d8c24ee?r=0&o=7&pid=1.7&rm=3&rurl=https%3a%2f%2fimg1.picmix.com%2foutput%2fstamp%2fnormal%2f1%2f6%2f6%2f1%2f1301661_47a59.gif&ehk=zy0%2fM9QyU%2fZMYtZI2M0rt2NSXsbbe2xXRHgxbtw%2b%2f2o%3d",
                                                                                                                  width=150,
                                                                                                                  height=150,
                                                                                                                  fit=ft.BoxFit.FILL,
                                                                                                                  ),
                                                                                                                  ft.Text(f"{text_name_of_products}", width=150, text_align=ft.MainAxisAlignment.CENTER,),
                                                                                                                  ft.Text(f"{text_price_of_products}", width=150, text_align=ft.MainAxisAlignment.CENTER,)
                                                  ]),on_click=math_logic_1,
                                                 style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=8)
                                              ))
                      New_buttons.append(new_resuable_button)
                else:
                     print("i tried")
                      
                    
                      

            #connecting_logic
            text_name_of_products.on_change=finish_adding
            text_price_of_products.on_change=finish_adding
            button_add.on_click=adding_finshed
            return_button.on_click=back_logic

            #render the text
            page.add(
                ft.Row(
                     controls=[
                         ft.Column([
                              add_product_alertdialog
                         ]),
                     ],alignment=ft.MainAxisAlignment.CENTER)
                )
            
#logic for the main page
    def math_logic_1():
        (number_of_items.value) = str(float(number_of_items.value)+1)
        page.update()

    def clear_all():
        number_of_items.value=0
        price_of_items.value=0
        tax_of_items.value=0
        search_input.value=""

    def calculate():
        price_of_items.value=str(float(number_of_items.value)*price)
        price_1=0.8695652173913043*float(price_of_items.value)
        tax_of_items.value=str(float(price_of_items.value)-price_1)

#info_collection_logic
    text_name_of_products: ft.TextField= ft.TextField(label="name of product",text_align=ft.TextAlign.LEFT, width=200)
    text_price_of_products: ft.TextField= ft.TextField(label="price of product",text_align=ft.TextAlign.LEFT, width=200)
    button_add: ft.Button = ft.Button(content="Add", width=200, disabled=True)
    return_button: ft.Button = ft.Button(ft.Text("Return"),ft.Icons.ARROW_BACK)
    save_button: ft.Button = ft.Button(ft.Text("Save"),ft.Icons.ARROW_FORWARD)
    centeral_allinemnt: ft.MainAxisAlignment = ft.MainAxisAlignment.CENTER
    add_product_alertdialog = ft.AlertDialog(
            open=True,modal=True,title=ft.Text("Welcome!"),content=ft.Column([
                text_name_of_products,
                text_price_of_products,
                button_add], tight=True),
                actions_alignment=ft.MainAxisAlignment.END,)
                #i will fix this later
    add_product_alertdialog_finish_message = ft.AlertDialog(
            title=ft.Text("Product Added"),
            content=(ft.Text(value=f"Product: {text_name_of_products.value} is added", size= 20)),
            actions=([ft.Row([ return_button , save_button],centeral_allinemnt)]))

    #sqlite database connection
    connect = sqlite3.connect("flet_cashier.db")
    cursor = connect.cursor()
    
    cursor.execute("""CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            price REAL NOT NULL
        )""")
    connect.commit()
    def products_sql_flet_input():
            cursor.execute("""INSERT INTO products (name, price) VALUES (?, ?)""", (text_name_of_products.value, text_price_of_products.value))
            connect.commit()
            cursor.execute("SELECT * FROM products")
            datas = cursor.fetchall()
            print(f"{datas}")
    
    output_display_container: list[ft.Row] = []
    def products_sql_flet_data():
            output_display_container.clear()
            cursor.execute("SELECT * FROM products")
            datas = cursor.fetchall()
            for data in datas:
                row_id = data[0]
                name = data[1]
                price = data[2]
                id_display = ft.Text(f"{row_id}", width=40)
                name_display = ft.Text(f"{name}", width=100)
                price_display = ft.Text(f"{price}", width=60)
                row_edit_btn = ft.IconButton(icon=ft.Icons.EDIT, on_click=lambda e, r_id=row_id: Edit_button(e, r_id))
                row_delete_btn = ft.IconButton(icon=ft.Icons.DELETE, on_click=lambda e, r_id=row_id:Delete_button (e, r_id))
                output_display= (ft.Row([id_display,name_display,price_display, row_edit_btn, row_delete_btn], alignment=ft.MainAxisAlignment.START, spacing=10 ))
                output_display_container.append(output_display)

    def Delete_button(e:ControlEvent, row_id: int):
            cursor.execute("""DELETE FROM products WHERE id = ?""", (row_id,))
            connect.commit()
            products_sql_flet_data()

    def Edit_button(e:ControlEvent, row_id: int):
            edit_button_logic(e, row_id)
            cursor.execute("""UPDATE products SET name = ?, price = ? WHERE id = ?""", (text_name_of_products.value, text_price_of_products.value, row_id,))
            connect.commit()
            products_sql_flet_data()
            edit_product_alert.open = False

    # buttons
    clear_all_button = ft.Button("clear All",icon=ft.Icons.CLEAR,on_click=clear_all,style=ft.ButtonStyle(bgcolor=ft.Colors.RED_400,color=ft.Colors.WHITE,))
    calculate_button = ft.Button("calculate",icon=ft.Icons.CALCULATE,on_click=calculate,style=ft.ButtonStyle(bgcolor=ft.Colors.BLUE_400,color=ft.Colors.WHITE))
    resuable_button = ft.Button(content=ft.Column([ft.Image(src="https://www.bing.com/th/id/OGC.121b6cf5f3c24410a98cecaf5d8c24ee?r=0&o=7&pid=1.7&rm=3&rurl=https%3a%2f%2fimg1.picmix.com%2foutput%2fstamp%2fnormal%2f1%2f6%2f6%2f1%2f1301661_47a59.gif&ehk=zy0%2fM9QyU%2fZMYtZI2M0rt2NSXsbbe2xXRHgxbtw%2b%2f2o%3d",
                                                            width=150,height=150,fit=ft.BoxFit.FILL,),
                                                            ft.Text("burger", width=150, text_align=ft.MainAxisAlignment.CENTER,),
                                                            ft.Text("$99.99", width=150, text_align=ft.MainAxisAlignment.CENTER,)]),
                                                            on_click=math_logic_1,style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=8)))
    add_button = ft.IconButton(ft.Icons.ADD,style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=10)),width=210, height=210,on_click=add_button_page,)     
    products_button = ft.Row(controls=[resuable_button,],scroll=ft.ScrollMode.AUTO,spacing=10, expand=True)
    #inputs
    search_input = ft.TextField(label="Search",hint_text="Enter name of product",keyboard_type=ft.KeyboardType.NUMBER,bgcolor=ft.Colors.WHITE,border_color=ft.Colors.BLUE_700,)
    Products_text = ft.Text("Products", size=30, weight=ft.FontWeight.BOLD, text_align=ft.TextAlign.START,)
    products_button = ft.Row(controls=[products_button,],scroll=ft.ScrollMode.AUTO,spacing=10, expand=True)
    resuable_containar = ft.Card(ft.Row(controls=[number_of_items,price_of_items,tax_of_items],alignment=ft.MainAxisAlignment.CENTER,width=300,height=100,spacing=10),bgcolor=ft.Colors.BLUE_100,)
    refresh_page = ft.IconButton(ft.Icons.REFRESH, on_click=lambda _: (products_sql_flet_data(), product_list.update()), tooltip="Refresh Page")    
    appbar = ft.AppBar(title=ft.Text("Cashier"), bgcolor=ft.Colors.BLUE_400, center_title=True, actions=[ft.IconButton(ft.Icons.POINT_OF_SALE, on_click=lambda _: cashier_page),ft.IconButton(ft.Icons.SETTINGS, on_click=lambda _: manager_page),refresh_page])
    save_button: ft.Button = ft.Button(ft.Text("Save"),ft.Icons.ARROW_FORWARD)
    clear_button: ft.Button = ft.Button(ft.Text("clear"),ft.Icons.CLEAR)
    close_edit_alert_button: ft.Button = ft.Button(ft.Text("close") ,ft.Icons.CLOSE )
    edit_product_alert = ft.AlertDialog(
        open=True,
        modal=True,
        title=ft.Text("edit product"),
        content=(ft.Column([text_name_of_products, text_price_of_products], scroll=ft.ScrollMode.AUTO, width=400, height=400)),
        actions=([ft.Row([save_button,close_edit_alert_button, clear_button], alignment=ft.MainAxisAlignment.CENTER, spacing=10)]),
        actions_alignment=ft.MainAxisAlignment.CENTER,)
    product_list = ft.Column(controls=output_display_container, scroll=ft.ScrollMode.AUTO, width=400, height=400)
    display_products = ft.Card(bgcolor=ft.Colors.BLUE_100, content=ft.Container(content=product_list), width=400, height=400, margin=10,)

    #flet functions
    def save_buttons(e :ControlEvent):
        print(f"{text_name_of_products.value},{text_price_of_products.value}")
        products_sql_flet_input()
        text_name_of_products.value=""
        text_price_of_products.value=""
        products_sql_flet_data()
        edit_product_alert.open = False

    def Clear_button(e :ControlEvent):
        text_name_of_products.value=""
        text_price_of_products.value=""
        products_sql_flet_data()

    def close_edit_alert(e: ControlEvent):
        edit_product_alert.open = False
        page.update()
        products_sql_flet_data()
        

    #connect logic
    save_button.on_click=save_buttons
    clear_button.on_click=Clear_button
    close_edit_alert_button.on_click = close_edit_alert
        
    def edit_button_logic(e: ControlEvent, row_id: int):
                    edit_product_alert.open = True
                    def back_logic(e: ControlEvent):
                                page.clean()
                                ft.run(main)
                    def finish_adding(e: ControlEvent):
                                if all([text_name_of_products.value,text_price_of_products.value]):
                                    button_add.disabled=False
                                else:
                                    button_add.disabled=True
                                page.update()

                    def adding_finshed(e: ControlEvent):
                                                print("Product: ", text_name_of_products.value)
                                                print("Price: ", text_price_of_products.value)
                                                products_sql_flet_input()
                                                edit_product_alert.open = False
                    #connecting_logic
                    text_name_of_products.on_change=finish_adding
                    text_price_of_products.on_change=finish_adding
                    button_add.on_click=adding_finshed
                    return_button.on_click=back_logic
                    
                                #render the text
                    page.add(
                        ft.Row(
                            controls=[
                            ft.Column([
                            edit_product_alert]),]
                            ,alignment=ft.MainAxisAlignment.CENTER))
    #casher page ui
    cashier_page = ft.Column([ft.Column([
                search_input,
                Products_text,
                ft.Divider(),
                products_button]),
            ft.Divider(),
            #maths and logic output ui
            ft.Container(
                resuable_containar,
                ),
            ft.Container(
                ft.Row( controls=[
                clear_all_button,
                calculate_button,]))])   

    manager_page = ft.Column([
        add_button,
        ft.Divider(),
        display_products
        
    ]) 

    
    
    products_sql_flet_data()
    page.add(
         #ui
        appbar,
        manager_page
        )

    

if __name__ == "__main__":
    ft.run(main)
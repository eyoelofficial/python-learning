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

def main(page: ft.Page):
    
    page.title = 'Cashier'
    page.theme_mode = ft.ThemeMode.LIGHT
    page.window.resizable = True
    page.padding = 20
    page.vertical_alignment = ft.MainAxisAlignment.START
    page.scroll = ft.ScrollMode.AUTO 

    current_id = [None]
    number_of_items = ft.Text(value="0", text_align=ft.TextAlign.CENTER, width=100)
    price_of_items = ft.Text(value="0", text_align=ft.TextAlign.CENTER, width=100)
    tax_of_items = ft.Text(value="0", text_align=ft.TextAlign.CENTER, width=100)
    price = 99.99

    New_buttons = []

    # Inputs for editing/adding products
    text_name_of_products: ft.TextField = ft.TextField(label="name of product", text_align=ft.TextAlign.LEFT, width=200)
    text_price_of_products: ft.TextField = ft.TextField(label="price of product", text_align=ft.TextAlign.LEFT, width=200)
    button_add: ft.Button = ft.Button(content="Add", width=200, disabled=True)
    return_button: ft.Button = ft.Button(ft.Text("Return"), ft.Icons.ARROW_BACK)
    save_button: ft.Button = ft.Button(ft.Text("Save"), ft.Icons.ARROW_FORWARD)
    clear_button: ft.Button = ft.Button(ft.Text("clear"), ft.Icons.CLEAR)
    close_edit_alert_button: ft.Button = ft.Button(ft.Text("close"), ft.Icons.CLOSE)

    # Alert Dialog
    edit_product_alert = ft.AlertDialog(
        open=False,
        modal=True,
        title=ft.Text("edit product"),
        content=ft.Column([text_name_of_products, text_price_of_products], scroll=ft.ScrollMode.AUTO, width=400, height=200),
        actions=[ft.Row([save_button, close_edit_alert_button, clear_button], alignment=ft.MainAxisAlignment.CENTER, spacing=10)],
        actions_alignment=ft.MainAxisAlignment.CENTER,
    )
    
    # Register dialog in page overlay so it can float and open/close properly
    page.overlay.append(edit_product_alert)

    def products_sql_flet_input():
        cursor.execute("""INSERT INTO products (name, price) VALUES (?, ?)""", (text_name_of_products.value, text_price_of_products.value))
        connect.commit()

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
            row_delete_btn = ft.IconButton(icon=ft.Icons.DELETE, on_click=lambda e, r_id=row_id: Delete_button(e, r_id))
            output_display = ft.Row([id_display, name_display, price_display, row_edit_btn, row_delete_btn], alignment=ft.MainAxisAlignment.START, spacing=10)
            output_display_container.append(output_display)
        product_list.update()

    def Delete_button(e: ControlEvent, row_id: int):
        cursor.execute("""DELETE FROM products WHERE id = ?""", (row_id,))
        connect.commit()
        products_sql_flet_data()

    def Edit_button(e: ControlEvent, row_id: int):
        current_id[0] = row_id
        cursor.execute("""SELECT name, price FROM products WHERE id = ?""", (row_id,))
        product = cursor.fetchone()
        if product:
            text_name_of_products.value = product[0]
            text_price_of_products.value = str(product[1])
        edit_product_alert.open = True
        page.update()

    def save_buttons(e: ControlEvent):
        if current_id[0] is not None:
            cursor.execute("""UPDATE products SET name = ?, price = ? WHERE id = ?""", (text_name_of_products.value, text_price_of_products.value, current_id[0]))
            connect.commit()
            products_sql_flet_data()
        edit_product_alert.open = False
        page.update()

    def Clear_button(e: ControlEvent):
        text_name_of_products.value = ""
        text_price_of_products.value = ""
        page.update()

    def close_edit_alert(e: ControlEvent):
        edit_product_alert.open = False
        page.update()

    # Connect button logic
    save_button.on_click = save_buttons
    clear_button.on_click = Clear_button
    close_edit_alert_button.on_click = close_edit_alert

    # Main page UI elements
    def math_logic_1():
        number_of_items.value = str(float(number_of_items.value) + 1)
        page.update()

    def clear_all():
        number_of_items.value = "0"
        price_of_items.value = "0"
        tax_of_items.value = "0"
        search_input.value = ""
        page.update()

    def calculate():
        price_of_items.value = str(float(number_of_items.value) * price)
        price_1 = 0.8695652173913043 * float(price_of_items.value)
        tax_of_items.value = str(float(price_of_items.value) - price_1)
        page.update()

    def add_button_page(e: ControlEvent):
        # Handle navigation or view switching for adding products if needed
        pass

    clear_all_button = ft.Button("clear All", icon=ft.Icons.CLEAR, on_click=clear_all, style=ft.ButtonStyle(bgcolor=ft.Colors.RED_400, color=ft.Colors.WHITE))
    calculate_button = ft.Button("calculate", icon=ft.Icons.CALCULATE, on_click=calculate, style=ft.ButtonStyle(bgcolor=ft.Colors.BLUE_400, color=ft.Colors.WHITE))
    
    reusable_button = ft.Button(content=ft.Column([
        ft.Image(src="https://www.bing.com/th/id/OGC.121b6cf5f3c24410a98cecaf5d8c24ee?r=0&o=7&pid=1.7&rm=3", width=150, height=150, fit=ft.BoxFit.FILL),
        ft.Text("burger", width=150, text_align=ft.TextAlign.CENTER),
        ft.Text("$99.99", width=150, text_align=ft.TextAlign.CENTER)
    ]), on_click=lambda _: math_logic_1(), style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=8)))
    
    add_button = ft.IconButton(ft.Icons.ADD, style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=10)), width=210, height=210, on_click=add_button_page)     
    
    search_input = ft.TextField(label="Search", hint_text="Enter name of product", bgcolor=ft.Colors.WHITE, border_color=ft.Colors.BLUE_700)
    Products_text = ft.Text("Products", size=30, weight=ft.FontWeight.BOLD)
    
    products_row = ft.Row(controls=[reusable_button], scroll=ft.ScrollMode.AUTO, spacing=10, expand=True)
    reusable_container = ft.Card(ft.Row(controls=[number_of_items, price_of_items, tax_of_items], alignment=ft.MainAxisAlignment.CENTER, width=300, height=100, spacing=10), bgcolor=ft.Colors.BLUE_100)
    refresh_page = ft.IconButton(ft.Icons.REFRESH, on_click=lambda _: products_sql_flet_data(), tooltip="Refresh Page")     
    
    appbar = ft.AppBar(title=ft.Text("Cashier"), bgcolor=ft.Colors.BLUE_400, center_title=True, actions=[refresh_page])
    
    product_list = ft.Column(controls=output_display_container, scroll=ft.ScrollMode.AUTO, width=400, height=400)
    display_products = ft.Card(bgcolor=ft.Colors.BLUE_100, content=ft.Container(content=product_list), width=400, height=400, margin=10)

    cashier_page = ft.Column([
        search_input,
        Products_text,
        ft.Divider(),
        products_row,
        ft.Divider(),
        ft.Container(reusable_container),
        ft.Container(ft.Row(controls=[clear_all_button, calculate_button]))
    ])  

    manager_page = ft.Column([
        add_button,
        ft.Divider(),
        display_products
    ]) 

    page.add(appbar, manager_page)
    products_sql_flet_data()

if __name__ == "__main__":
    ft.run(main)
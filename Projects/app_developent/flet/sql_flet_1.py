import flet as ft
import sqlite3
from flet import ControlEvent

#sql
connect=sqlite3.connect("sql_flet_2.db")
cursor=connect.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS test(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    number INTEGER
)
""")
connect.commit()

def sql_flet_input():
    cursor.execute("""
        INSERT INTO test(name, number)
        VALUES(?,?)
    """,(name_input.value,number_input.value))
    connect.commit()
    cursor.execute("SELECT * FROM test")
    datas= cursor.fetchall()
    print(f"{datas}")

output_display_container: list[ft.Row] = []
def sql_flet_data():
    output_display_container.clear()
    cursor.execute("SELECT * FROM test")
    datas= cursor.fetchall()
    for data in datas:
        row_id = data[0]
        name = data[1]
        number = data[2]
        id_display = ft.Text(f"{row_id}", width=100)
        name_display = ft.Text(f"{name}", width=100)
        number_display = ft.Text(f"{number}", width=60)
        row_edit_btn = ft.IconButton(icon=ft.Icons.EDIT, on_click=lambda e, r_id=row_id: Edit_button(e, r_id))
        row_delete_btn = ft.IconButton(icon=ft.Icons.DELETE, on_click=lambda e, r_id=row_id: Delete_button(e, r_id))
        output_display= (ft.Row([id_display,name_display,number_display, row_edit_btn, row_delete_btn], alignment=ft.MainAxisAlignment.START, spacing=10 ))
        output_display_container.append(output_display)



def Delete_button(e:ControlEvent, row_id: int):
    cursor.execute("""DELETE FROM test WHERE id = ?""", (row_id,))
    connect.commit()
    sql_flet_data()

def Edit_button(e:ControlEvent, row_id: int):
    edit_product_alert.open = True
    cursor.execute("""UPDATE test SET name = ?, number = ? WHERE id = ?""", (name_input.value, number_input.value, row_id,))
    connect.commit()
    sql_flet_data()
    edit_product_alert.open = False


#flet_inputs_and_buttons
output: ft.Column= ft.Column(spacing=10,scroll=ft.ScrollMode.AUTO,width=400,height=400)
name_input: ft.TextField= ft.TextField(label="Text",text_align=ft.TextAlign.LEFT, width=200)
number_input: ft.TextField= (ft.TextField(label="Number",text_align=ft.TextAlign.LEFT, width=200))
save_button: ft.Button = ft.Button(ft.Text("save"),ft.Icons.SAVE)
clear_button: ft.Button = ft.Button(ft.Text("clear"),ft.Icons.CLEAR)
listview = ft.ListView(output_display_container, scroll=ft.ScrollMode.AUTO, width=400, height=400)
edit_product_alert = ft.AlertDialog(
    open=True,
    modal=True,
    title=ft.Text("edit product"),
    content=(ft.Column([name_input, number_input], scroll=ft.ScrollMode.AUTO, width=400, height=400)),
    actions=([ft.Row([save_button, clear_button], alignment=ft.MainAxisAlignment.CENTER, spacing=10)]),
    actions_alignment=ft.MainAxisAlignment.CENTER,)


#flet_ui
app_ui_input = ft.Row([ft.Column([name_input, number_input],)], alignment=ft.MainAxisAlignment.CENTER, spacing=10,)
app_ui_buttons= ft.Row([save_button, clear_button], alignment=ft.MainAxisAlignment.CENTER, spacing=10)
app_ui_output= ft.Row([ft.Column([listview], scroll=ft.ScrollMode.AUTO, width=400, height=400)], alignment=ft.MainAxisAlignment.CENTER, spacing=10)

#flet functions
def save_buttons(e :ControlEvent):
    print(f"{name_input.value},{number_input.value}")
    sql_flet_input()
    name_input.value=""
    number_input.value=""
    sql_flet_data()

def Clear_button(e :ControlEvent):
    name_input.value=""
    number_input.value=""
    sql_flet_data()

#connect logic
save_button.on_click=save_buttons
clear_button.on_click=Clear_button

#create a page
def main(page: ft.Page):
    page.title="sql test one"
    page.theme_mode=ft.ThemeMode.LIGHT
    page.scroll=ft.ScrollMode.AUTO 
    page.window.resizable = True
    sql_flet_data()
    page.add(
        ft.Column([app_ui_input,app_ui_buttons,app_ui_output], alignment=ft.MainAxisAlignment.CENTER,)
    )
if __name__ == "__main__":
    ft.run(main)
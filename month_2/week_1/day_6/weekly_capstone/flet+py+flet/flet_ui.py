import flet as ft
import sqlite3

connect = sqlite3.connect("C:\\Dev\\Projects\\python_learning\\month_2\\week_1\\day_6\\weekly_capstone\\flet+py+flet\\weather_sql_data.db")
cursor = connect.cursor()

def extract_info():
    cursor.execute("SELECT * FROM weather")
    data = cursor.fetchall()
    print(len(data))
    for item in data:
        print(len(item))

def main(Page: ft.Page):
    Page.title = "weather app"
    Page.bgcolor = ft.Colors.BLUE_500
    Page.window.resizable = True
    Page.padding = 20
    Page.vertical_alignment = ft.MainAxisAlignment.START
    Page.scroll=ft.ScrollMode.AUTO 


    #ui
    header = ft. Column(width=50, opacity=1, controls=[(ft.Row(controls=[ft.Icon(ft.Icons.LOCATION_ON), (ft.Text("Addis Ababa,ET", size=20, italic=True, font_family="Nunito", text_align=ft.TextAlign.LEFT)), ft.Text("date", size=15, font_family="Nunito")]))])
    content = ft.Card(content=ft.Container(content=ft.ListView(height=300, controls=[ft.Icon(ft.Icons.CLOUD, size=200,), ft.Text("00", text_align=ft.TextAlign.CENTER, size=20), ft.Text("words", text_align=ft.TextAlign.CENTER, size=12), ft.Text("more words", text_align=ft.TextAlign.CENTER, size=10)]),bgcolor=ft.Colors.BLUE_400, border_radius=10, ))
    icons = ft.Card(content=ft.Container(width=120, height=120))
    main_info_row = ft.Row(controls=[icons, icons, icons])
    card = ft.Card(content=ft.Container(content=ft.ListView(height=300, controls=[]),bgcolor=ft.Colors.BLUE_400, border_radius=10, ))
    
    
    Page.add(
        header,
        content,
        main_info_row,
        ft.Divider(),
        card
        
    )
    
extract_info()
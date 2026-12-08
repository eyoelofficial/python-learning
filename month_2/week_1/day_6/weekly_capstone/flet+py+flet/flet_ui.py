import flet as ft
import sqlite3

connect = sqlite3.connect("C:\\Dev\\Projects\\python_learning\\month_2\\week_1\\day_6\\weekly_capstone\\flet+py+flet\\weather_sql_data.db")
cursor = connect.cursor()



def main(Page: ft.Page):
    Page.title = "weather app"
    Page.theme_mode = ft.ThemeMode.SYSTEM
    Page.window.resizable = True
    Page.padding = 20
    Page.vertical_alignment = ft.MainAxisAlignment.START
    Page.scroll=ft.ScrollMode.AUTO 

    icon = ft.Container(bgcolor=ft.Colors.BLUE_200, width= 120, height= 10, border_radius=5)
    icon_row = ft.Row(controls=[icon, icon, icon], scroll=ft.ScrollMode.AUTO)
    border = ft.Divider()
    column = ft.Column(controls=
                       [
                        icon_row,
                        border]
                       , alignment=ft.MainAxisAlignment.CENTER)

    Page.add(
        column
    )
    

ft.run(main)
import flet as ft
def main(page: ft.Page):
    page.title = 'My second Flet App'
    page.theme_mode = ft.ThemeMode.LIGHT
    page.window.resizable = True
    page.padding = 20
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.bgcolor = ft.Colors.BLUE_100

#input fields for the app
    celcius_input = ft.TextField(
        label="Celcius",
        hint_text="Enter temperature in Celcius",
        keyboard_type=ft.KeyboardType.NUMBER,
        bgcolor=ft.Colors.WHITE,
        border_color=ft.Colors.BLUE_700,
        on_change=lambda e: convert_to_Celcius(e.control.value)
    )

    fahreniet_input = ft.TextField(
        label="Fahreniet",
        hint_text="Enter temperature in Fahreniet",
        keyboard_type=ft.KeyboardType.NUMBER,
        bgcolor=ft.Colors.WHITE,
        border_color=ft.Colors.BLUE_700,
        on_change=lambda e: convert_to_Fahreniet(e.control.value)
    )

    kelvin_input = ft.TextField(
        label="Kelvin",
        hint_text="Enter temperature in Kelvin",
        keyboard_type=ft.KeyboardType.NUMBER,
        bgcolor=ft.Colors.WHITE,
        border_color=ft.Colors.BLUE_700,
        on_change=lambda e: convert_to_Kelvin(e.control.value)
    )
#add functionality to the app

    def convert_to_Celcius(value):
        if value and value.strip():
            try:
                Celcius = (float(value))
                fahreniet = (Celcius * 9/5) + 32
                kelvin = Celcius + 273.15

                fahreniet_input.value = f"{fahreniet:.2f}"
                kelvin_input.value = f"{kelvin:.2f}"
                page.update()
            except ValueError:
                celcius_input.value = f"ERROR!"
                page.update()

    def convert_to_Kelvin(value):
            if value and value.strip():
                try:
                    kelvin = (float(value))
                    Celcius = kelvin - 273.15
                    fahreniet = (Celcius * 9/5) + 32

                    celcius_input.value = f"{Celcius:.2f}"
                    fahreniet_input.value = f"{fahreniet:.2f}"
                    page.update()
                except ValueError:
                    kelvin_input.value = f"ERROR!"
                    page.update()

    def convert_to_Fahreniet(value):
            if value and value.strip():
                try:
                    fahreniet = (float(value))
                    Celcius = (fahreniet - 32) * 5/9
                    kelvin = Celcius + 273.15
    
                    celcius_input.value = f"{Celcius:.2f}"
                    kelvin_input.value = f"{kelvin:.2f}"
                    page.update()
                except ValueError:
                    fahreniet_input.value = f"ERROR!"
                    page.update()
    def clear_all(e):
        celcius_input.value = ""
        fahreniet_input.value = ""
        kelvin_input.value = ""
        page.update()

# Create the main UI -> container
    page.add(
        ft.Column([
            ft.Text(
                "temperature converter",
                size=30,
                weight=ft.FontWeight.BOLD,
                text_align=ft.TextAlign.START,
            ),
            ft.Divider(height=20,
                       thickness=2,
                       ),

                       celcius_input,
                       ft.Divider(height=10,
                                  thickness=2,),
                       fahreniet_input,
                       ft.Divider(height=10,
                                  thickness=2,),
                       kelvin_input,
                       ft.Divider(height=20,
                                  thickness=2,),
                        ft.Button("clear All",
                                  icon=ft.Icons.CLEAR,
                                  on_click=clear_all,
                                  style=ft.ButtonStyle(
                                      bgcolor=ft.Colors.RED_400,
                                      color=ft.Colors.WHITE
                                  )),
                ft.Divider(height=20),
                ft.Container(
                    content=ft.Column([
                        ft.Text("Convestion Formulas:", weight=ft.FontWeight.BOLD),
                        ft.Text(" Celcius to Fahreniet: (C * 9/5) + 32"),
                        ft.Text(" Fahreniet to Celcius: (F - 32) * 5/9"),
                        ft.Text(" Celcius to Kelvin: C + 273.15"),
                        ft.Text(" Kelvin to Celcius: K - 273.15"),
                    ], spacing=5),
                    padding=ft.padding.Padding(15),
                    bgcolor=ft.Colors.WHITE,
                    border_radius=10,

                )
        ],scroll=ft.ScrollMode.AUTO,
          spacing=10, expand=True)
    )

if __name__ == "__main__":
    ft.run(main)
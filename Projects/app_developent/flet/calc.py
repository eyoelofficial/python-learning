import flet as ft

def main(page: ft.Page):
    
    page.title = "calc app"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.window.resizable = True
    page.padding = 20
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    result = ft.Text(value="0", color=ft.Colors.WHITE, size=20)

    @ft.control
    class CalcButton(ft.Button):
        expand: int = 1

    @ft.control
    class DigitButton(CalcButton):
        bgcolor: ft.Colors = ft.Colors.WHITE_24
        color: ft.Colors = ft.Colors.WHITE

    @ft.control
    class ActionButton(CalcButton):
        bgcolor: ft.Colors = ft.Colors.ORANGE
        color: ft.Colors = ft.Colors.WHITE

    @ft.control
    class ExtraActionButton(CalcButton):
        bgcolor: ft.Colors = ft.Colors.BLUE_GREY_100
        color: ft.Colors = ft.Colors.BLACK

    

    page.add(
        ft.Container(
                    bgcolor=ft.Colors.BLACK,
                    border_radius=ft.BorderRadius.all(20),
                    padding=20,
                    content = ft.Column(
                                controls=[
                                    ft.Row(
                                        controls=[result],
                                        alignment=ft.MainAxisAlignment.END,
                                    ),
                                    ft.Row(
                                        controls=[
                                            ExtraActionButton(content="AC", on_click=button_clicked),
                                            ExtraActionButton(content="+/-", on_click=button_clicked),
                                            ExtraActionButton(content="%", on_click=button_clicked),
                                            ActionButton(content="/", on_click=button_clicked),
                                        ]
                                    ),
                                    ft.Row(
                                        controls=[
                                            DigitButton(content="7", on_click=button_clicked),
                                            DigitButton(content="8", on_click=button_clicked),
                                            DigitButton(content="9", on_click=button_clicked),
                                            ActionButton(content="*", on_click=button_clicked),
                                        ]
                                    ),
                                    ft.Row(
                                        controls=[
                                            DigitButton(content="4", on_click=button_clicked),
                                            DigitButton(content="5", on_click=button_clicked),
                                            DigitButton(content="6", on_click=button_clicked),
                                            ActionButton(content="-", on_click=button_clicked),
                                        ]
                                    ),
                                    ft.Row(
                                        controls=[
                                            DigitButton(content="1", on_click=button_clicked),
                                            DigitButton(content="2", on_click=button_clicked),
                                            DigitButton(content="3", on_click=button_clicked),
                                            ActionButton(content="+", on_click=button_clicked),
                                        ]
                                    ),
                                    ft.Row(
                                        controls=[
                                            DigitButton(content="0", expand=2, on_click=button_clicked),
                                            DigitButton(content=".", on_click=button_clicked),
                                            ActionButton(content="=", on_click=button_clicked),
                                        ]
                                    ),
                                ]
                            )
                ),
    )

    

if __name__ == "__main__":
    ft.run(main)
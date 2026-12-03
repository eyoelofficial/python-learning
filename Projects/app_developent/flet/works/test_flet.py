import flet as ft

def main(page: ft.Page):
    page.title = 'My First Flet App'
    page.theme_mode = ft.ThemeMode.LIGHT
    page.window.resizable = True
    page.padding = 20
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    text_number:ft.Text = ft.Text(value="0", text_align=ft.TextAlign.CENTER, width=100)

    def increment():
        text_number.value = str(int(text_number.value)+1)
        page.update()

    def decrement():
        text_number.value = str(int(text_number.value)-1)
        page.update()

    page.add(
        ft.Row(
            controls=[ft.IconButton(icon=ft.Icons.REMOVE, on_click=decrement), text_number, ft.IconButton(icon=ft.Icons.ADD, on_click=increment)],
            alignment=ft.MainAxisAlignment.CENTER,
            expand=True,
        )
    )


if __name__ == "__main__":
    ft.run(main)

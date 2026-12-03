import flet as ft
from flet import TextField, Checkbox, Button, Column, Row, Text
from flet import ControlEvent

def main(page: ft.Page):
    page.title = 'Login'
    page.theme_mode = ft.ThemeMode.LIGHT
    page.window.resizable = False
    page.padding = 20
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.window.width = 400
    page.window.height = 400

    # Create input fields for username and password
    text_username: TextField= TextField(label="Username",text_align=ft.TextAlign.LEFT, width=200)
    text_password: TextField= TextField(label="password",text_align=ft.TextAlign.LEFT, width=200, password=True)
    checkbox_signup: Checkbox = Checkbox(label="i agree with the terms and conditions", value=False)
    button_submit: Button = Button(content="Sign up", width=200, disabled=True)

    #
    def valaidate(e: ControlEvent):
        if all([text_password.value, text_username.value, checkbox_signup.value]):
            button_submit.disabled = False
        else:
            button_submit.disabled = True

        page.update()

    def submit(e: ControlEvent):
        print("username: ", text_username.value)
        print("password: ", text_password.value)

        page.clean()
        page.add(
            Row(
                controls=[Text(value=f"Welcome: {text_username.value}", size= 20)],
                alignment=ft.MainAxisAlignment.CENTER
            )
        )

    checkbox_signup.on_change = valaidate
    text_username.on_change =valaidate
    text_password.on_change=valaidate   
    button_submit.on_click= submit

    #render the a main page
    page.add(
        Row(
            controls=[
                Column([
                    text_username,
                    text_password,
                    checkbox_signup,
                    button_submit
                
                ])
            ], alignment=ft.MainAxisAlignment.CENTER
        )
    )
        
if __name__ == "__main__":
    ft.run(main)
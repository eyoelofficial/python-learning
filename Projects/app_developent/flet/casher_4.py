import flet as ft
from flet import ControlEvent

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

    #logic
    def add_button_page(e: ControlEvent):
            page.title = 'add products'
            page.theme_mode = ft.ThemeMode.LIGHT
            page.padding = 20
            page.vertical_alignment = ft.MainAxisAlignment.CENTER

            #info_collection_logic
            text_name_of_products: ft.TextField= ft.TextField(label="name of product",text_align=ft.TextAlign.LEFT, width=200)
            text_price_of_products: ft.TextField= ft.TextField(label="price of product",text_align=ft.TextAlign.LEFT, width=200)
            button_add: ft.Button = ft.Button(content="Add", width=200, disabled=True)
            return_button: ft.Button = ft.Button(ft.Text("Return"),ft.Icons.ARROW_BACK)
            save_button: ft.Button = ft.Button(ft.Text("Save"),ft.Icons.ARROW_FORWARD)
            centeral_allinemnt: ft.MainAxisAlignment = ft.MainAxisAlignment.CENTER
            add_product_alertdialog = ft.AlertDialog(
                    open=True,
                    modal=True,
                    title=ft.Text("Welcome!"),
                    content=ft.Column([                              
                              text_name_of_products,
                              text_price_of_products,
                              button_add], tight=True),                    
                    actions_alignment=ft.MainAxisAlignment.END,)
            #i will fix this later
            add_product_alertdialog_finish_message = ft.AlertDialog(
                                          title=ft.Text("Product Added"),
                                          content=(ft.Text(value=f"Product: {text_name_of_products.value} is added", size= 20)),
                                          actions=([ft.Row([ return_button , save_button],centeral_allinemnt)])
                                    )
            

            #the_main_logic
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
                    for product in New_buttons:
                        if product != text_name_of_products.value:
                            New_buttons.append(
                                new_resuable_button = ft.Button(
                                content=ft.Column([
                                     ft.Image(src="https://www.bing.com/th/id/OGC.121b6cf5f3c24410a98cecaf5d8c24ee?r=0&o=7&pid=1.7&rm=3&rurl=https%3a%2f%2fimg1.picmix.com%2foutput%2fstamp%2fnormal%2f1%2f6%2f6%2f1%2f1301661_47a59.gif&ehk=zy0%2fM9QyU%2fZMYtZI2M0rt2NSXsbbe2xXRHgxbtw%2b%2f2o%3d",
                                    width=150,
                                    height=150,
                                    fit=ft.BoxFit.FILL,
                                    ),
                                    ft.Text(f"{text_name_of_products.value}", width=150, text_align=ft.MainAxisAlignment.CENTER,),
                                    ft.Text(f"{text_price_of_products.value}", width=150, text_align=ft.MainAxisAlignment.CENTER,)
                                    ]),on_click=math_logic_1, style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=8))),)
                            
                        else:
                            print("i tried")
                        
                    add_product_alertdialog.open = False
                    add_product_alertdialog_finish_message.open = True
                    add_product_alertdialog_finish_message.open = False
                    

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
            

    def math_logic_1():
        (number_of_items.value) = str(float(number_of_items.value)+1)
        page.update()

    def clear_all():
        number_of_items.value=0
        price_of_items.value=0
        tax_of_items.value=0

    def calculate():
        price_of_items.value=str(float(number_of_items.value)*price)
        price_1=0.8695652173913043*float(price_of_items.value)
        tax_of_items.value=str(float(price_of_items.value)-price_1)



    #ui
    resuable_button = ft.Button(
                            content=ft.Column([
                                ft.Image(src="https://www.bing.com/th/id/OGC.121b6cf5f3c24410a98cecaf5d8c24ee?r=0&o=7&pid=1.7&rm=3&rurl=https%3a%2f%2fimg1.picmix.com%2foutput%2fstamp%2fnormal%2f1%2f6%2f6%2f1%2f1301661_47a59.gif&ehk=zy0%2fM9QyU%2fZMYtZI2M0rt2NSXsbbe2xXRHgxbtw%2b%2f2o%3d",
                                                                                            width=150,
                                                                                            height=150,
                                                                                            fit=ft.BoxFit.FILL,
                                                                                            ),
                                                                                            ft.Text("burger", width=150, text_align=ft.MainAxisAlignment.CENTER,),
                                                                                            ft.Text("$99.99", width=150, text_align=ft.MainAxisAlignment.CENTER,)
                            ]),on_click=math_logic_1,
                           style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=8)
                        ))
    
    add_button = ft.IconButton(
        ft.Icons.ADD,
        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=10)),width=210, height=210,
        on_click=add_button_page,
    )
    
    resuable_containar = ft.Card(
                ft.Row(
                controls=[number_of_items,price_of_items,tax_of_items],
                alignment=ft.MainAxisAlignment.CENTER,
                width=300,
                height=100,
                spacing=10
                ),
                bgcolor=ft.Colors.BLUE_100,
                )
    
    #inputs
    search_input = ft.TextField(
            label="Search",
            hint_text="Enter name of product",
            keyboard_type=ft.KeyboardType.NUMBER,
            bgcolor=ft.Colors.WHITE,
            border_color=ft.Colors.BLUE_700,
            )

    page.add(
        ft.Column([
            search_input,
            ft.Text(
                "Products",
                size=30,
                weight=ft.FontWeight.BOLD,
                text_align=ft.TextAlign.START,
            ),
            ft.Divider(),
            ft.Row(
                controls=[
                    add_button,
                ],scroll=ft.ScrollMode.AUTO,
          spacing=10, expand=True
            )
        ]),
        ft.Divider(),
        ft.Container(
            resuable_containar,
            ),
        ft.Container(
            ft.Row( controls=[
            (ft.Button("clear All",
                    icon=ft.Icons.CLEAR,
                    on_click=clear_all,
                    style=ft.ButtonStyle(
                    bgcolor=ft.Colors.RED_400,
                    color=ft.Colors.WHITE,
                    ))),
            (ft.Button("calculate",
                                icon=ft.Icons.CALCULATE,
                                on_click=calculate,
                                style=ft.ButtonStyle(
                                bgcolor=ft.Colors.BLUE_400,
                                color=ft.Colors.WHITE
                                )))])),
        
    )

if __name__ == "__main__":
    ft.run(main)
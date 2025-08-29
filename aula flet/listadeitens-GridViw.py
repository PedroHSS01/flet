import flet as ft
import os

os.environ["FLET_WS_MAX_MESSAGE_SIZE"] = "80000000"

def main(page: ft.Page):
    linha = ft.Row(wrap=True, scroll="always", expand=True)
    page.add(linha)

    for i in range(10500):
        linha.controls.append(
            ft.Container(
                ft.Text(f"Item {i}"),
                width=10,
                height=15,
                alignment=ft.alignment.center,
                bgcolor=ft.Colors.DEEP_ORANGE_400,
                border=ft.border.all(2, ft.Colors.RED_700),
                border_radius=ft.border_radius.all(10)

            )
        )
    
    page.update()


ft.app(target=main, view=ft.WEB_BROWSER)
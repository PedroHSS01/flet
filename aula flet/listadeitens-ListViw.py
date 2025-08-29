import flet as ft

def main(page: ft.Page ):
    lista = ft.ListView(spacing=5, expand=True)
    for i in range(200):
        lista.controls.append(ft.Text(f'Essa é a linhas {i}'))
    page.add(lista)

ft.app(target=main, view=ft.WEB_BROWSER)
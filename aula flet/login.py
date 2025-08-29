import flet as ft

def main(page):

    def login(e):
        if not usuarios.value:
            usuarios.error_text = "Campo vazio por favor preencha!"
            page.update()
        if not senhas.value:
            senhas.error_text = "Campo obrigatório"
            page.update()
        else:
            nome = usuarios.value
            senha = senhas.value
            print(f'Nome: {nome}\nSenha: {senha}')
            
            page.clean()
            page.add(ft.Text(f'Olá, {nome}!\nSeja bem-vindo.'))
            pass

    usuarios =ft.TextField(label="Digite seu nome")
    senhas = ft.TextField(label='Digite sua senha')
    
    page.add(
        usuarios,
        senhas,
        ft.ElevatedButton('Clique aqui', on_click=login)
    )
ft.app(target=main)
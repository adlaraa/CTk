import customtkinter as ctk
from PIL import Image 

ctk.set_appearance_mode("dark")

# Função que será chamada ao clicar no botão
def minha_funcao():
    print("Ícone foi clicado!")

# Janela principal
window = ctk.CTk()
window.geometry("300x200")

# Carregar o ícone
icone = ctk.CTkImage(
    dark_image=Image.open("icone.png"),   # para modo escuro
    size=(20, 20)  # tamanho do ícone
)

# Criar o botão só com o ícone
botao_icone = ctk.CTkButton(
    window,
    text="",           # sem texto
    image= icone      # ícone
    width=20,          # largura do botão
    height=20,         # altura do botão
    fg_color="transparent",  # deixa fundo transparente
    hover_color="#444",      # cor ao passar o mouse
    command=minha_funcao)    # função ao clicar  

botao_icone.pack(pady=10)
icone = ('eye.png')
#aparência
ctk.set_appearance_mode ('dark')

#funções e funcionalidade
def validar_login():
    usuario = campo_usuario.get()
    senha = campo_senha.get()
    #verificar se usuario Débora e a senha Mb@4934728
    if usuario == 'Débora' and senha == 'Mb@4934728':
        resultado_login.configure(text= 'Login feito com sucesso', text_color='green')
    else:
        resultado_login.configure(text='Login incorreto', text_color='red')

#janela
window = ctk.CTk()
window.title('Metereologia')
window.geometry ('500x400')

#label
label_usuario = ctk.CTkLabel(window,text='Usuario')
label_usuario.pack(pady=10)

#entry (campo)
campo_usuario = ctk.CTkEntry(window,placeholder_text='Digite seu usuario')
campo_usuario.pack(pady=10)
#label

label_senha = ctk.CTkLabel(window,text='Senha')
label_senha.pack(pady=10)

#campo senha com ocultação
campo_senha = ctk.CTkEntry(window,placeholder_text='Digite a senha', show = "*")
campo_senha.pack(pady=10)

#button
botao_login = ctk.CTkButton(window,text='Login', command= validar_login)
botao_login.pack(pady=10)

#campo feedback 
resultado_login = ctk.CTkLabel(window, text='')
resultado_login.pack(pady=10)

# Carrega o ícone
icone_login = ctk.CTkImage()
light_image=Image.open("eye.png"),
dark_image=Image.open("eye-crossed.png"),
size=(20, 20)
##COPIA PRA NÃO FAZER CAGADA
#IA - 2
import customtkinter as ctk
from PIL import Image 
import os

ctk.set_appearance_mode("dark")

# Função que será chamada ao clicar no botão
def minha_funcao():
    print("Ícone foi clicado!")

# Janela principal
window = ctk.CTk()
window.geometry("300x200")

import customtkinter
from PIL import Image, ImageTk

window = customtkinter.CTk()
window.geometry("400x200")

# Carrega a imagem
file_path = os.path.dirname(os.path.realpath(__file__))
image_1 = customtkinter.CTkImage(Image.open(file_path + 
                        "/add-eye-crossed.png"),size=(20,20))

image_2 = customtkinter.CTkImage(Image.open(file_path + 
                        "/add-eye.png"),size=(20,20))   

minha_imagem = CTkImage(Image.open("eye.png"), size= (20,20))
label = CTkLabel(tela, image=minha_imagem ,bg_color="white")
label.pack(pady=20)

# Cria um botão com o ícone
#button = customtkinter.CTkButton(master=app, image=my_image, text="Botão com Ícone", command=lambda: print("Botão clicado"))
#button.pack(pady=20, padx=20)

frame = customtkinter.CTkFrame(master=window, corner_radius= 20)
frame.pack (pady=20, padx = 20 , fill = 'both', expand=True)
# Criar o botão só com o ícone
botao_icone = ctk.CTkButton (master=frame,
                image= image_1
                window,
                text="add",           # sem texto
                corner_radius=8
                width=20,          # largura do botão
                height=20,         # altura do botão
                font= ('Arial', 20)
                fg_color="transparent",  # deixa fundo transparente
                border_spacing= ('10')
botao_icone.pack(padx=20 , pady=20)
window.mainloop()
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
campo_senha = ctk.CTkEntry(window,placeholder_text='Digite a senha', show = "**")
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
size=(20, 20))
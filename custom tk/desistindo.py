from customtkinter import*
from PIL import Image
import customtkinter
from PIL import Image, ImageTk
window = customtkinter.CTk()
window.geometry("400x200")

tela = CTk()
tela.geometry("200x200")
tela.title("sla")
tela.config(background= "black")
tela.resizable(False , False)
minha_imagem = CTkImage(Image.open("eye"), size= (20,20))
label = CTkLabel(tela, image=minha_imagem ,bg_color="white")
label.pack(pady=20)
tela.mainloop()

imagem = customtkinter.CTKImage (light_image = Image.open('c:\Users\debla\Downloads\eye-crossed.png'),dark_image=Image.open('eye.png'))
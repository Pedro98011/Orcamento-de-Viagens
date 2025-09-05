from tkinter import*
from tkinter import Tk, StringVar, ttk
from tkinter import messagebox

from PIL import Image, ImageTk


##############    Cores    ##############

co0 = "#2e2d2b"  # Preta
co1 = "#feffff"  # branca
co2 = "#4fa882"  # verde
co3 = "#38576b"  # valor
co4 = "#403d3d"   # letra
co5 = "#e06636"   # - profit
co6 = "#038cfc"   # azul
co7 = "#3fbfb9"   # verde
co8 = "#263238"   # + verde
co9 = "#e9edf5"   # + verde
co10 ="#6e8faf"  # 
co11 = "#f2f4f2"

colors = ['#5588bb', '#66bbbb','#99bb55', '#ee9944', '#444466', '#bb5555']


# Criando janela ---------------------------------

janela = Tk()
janela.title("")
janela.geometry('820x610')
janela.configure(background=co1)
janela.resizable(width=FALSE, height=FALSE)

style = ttk.Style(janela)

# Frames -----------------------------------------

frameCima = Frame(janela, width=1043, height=50, bg=co1)
frameCima.grid(row=0, column=0)

frameMeio = Frame(janela, width=1043, height=290, bg=co1, padx=10)
frameMeio.grid(row=1, column=0)

frame_esquerda = Frame(frameMeio, width=250, height=290, bg=co9, pady=0, relief= "raised")
frame_esquerda.place(x=0, y=5)

frame_direita = Frame(frameMeio, width=630, height=290, bg=co1, pady=0, relief= "raised")
frame_direita.place(x=250, y=5)

frameBaixo = Frame(janela, width=820, height=300, bg=co1)
frameBaixo.grid(row=2, column=0, pady=0, padx=10, sticky=NSEW)


# LOGO -------------------------------------------

app_ = Label(frameCima,text="Orçamento de viagens", compound=LEFT, padx=5, anchor=NW, font=('Verdana 20'), bg=co1, fg=co4)
app_.place(x=0, y=0)

# Abrindo imagem 

app_img = Image.open('viagens.png')
app_img = app_img.resize((45,45))
app_img = ImageTk.PhotoImage(app_img)

app_logo = Label(frameCima, image = app_img, width = 900, compound= LEFT, padx=5, anchor=NW, bg=co1, fg=co4)
app_logo.place(x=320, y=0)


# Trabalhando no frame esquerda

def Totais():
    l_nome = Label(frame_esquerda, text="Meus orçamentos e despesas", width=31, anchor=NW, font=('Verdana 11'), bg=co3, fg=co1)
    l_nome.place(x=0, y=0)

    # Orçamento Total
    l_total_orcamento = Label(frame_esquerda, text='Orçamento Total', anchor=E, font=('Verdana 10'), bg=co9, fg=co0)
    l_total_orcamento.place(x=10, y=50)

    valor_total = 10000

    l_orcamento = Label(frame_esquerda, text='${:,.2f}'.format(valor_total),width=20, anchor=NW, font=('Verdana 12'), bg=co1, fg=co4)
    l_orcamento.place(x=10, y=80)





    # Despesas Totais
    l_total_despesa = Label(frame_esquerda, text='Despesas Totais', anchor=E, font=('Verdana 10'), bg=co9, fg=co0)
    l_total_despesa.place(x=10, y=120)

    valor_despesa = 10000

    l_despesa = Label(frame_esquerda, text='${:,.2f}'.format(valor_despesa),width=20, anchor=NW, font=('Verdana 12'), bg=co1, fg=co4)
    l_despesa.place(x=10, y=150)






    # Restante Total
    l_total_restante = Label(frame_esquerda, text='Total Restante', anchor=E, font=('Verdana 10'), bg=co9, fg=co0)
    l_total_restante.place(x=10, y=190)

    valor_restante = 10000

    l_restante = Label(frame_esquerda, text='${:,.2f}'.format(valor_restante),width=20, anchor=NW, font=('Verdana 12'), bg=co1, fg=co4)
    l_restante.place(x=10, y=220)
    





Totais()
janela.mainloop()



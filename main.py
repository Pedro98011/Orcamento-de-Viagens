from tkinter import*
from tkinter import Tk, StringVar, ttk
from tkinter import messagebox

from PIL import Image, ImageTk

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
from matplotlib.figure import Figure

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

    # Gráfico --------------------------------

def grafico():
    # faça figura e atribua objetos de eixo
    figura = plt.Figure(figsize=(7, 4), dpi=87)
    ax = figura.add_subplot(111)

    lista_valores = [56,78,45,92]
    lista_categorias = ['Alimentacao', 'Transporte', 'Acomodacao','Entreterimento']

   # only "explode" the 2nd slice (i.e. 'Hogs')

    explode = []
    for i in lista_categorias:
        explode.append(0.05)

    ax.pie(lista_valores, explode=explode, wedgeprops=dict(width=0.2), autopct='%1.1f%%', colors=colors,shadow=True, startangle=90)

    ax.legend(lista_categorias, loc="center right", bbox_to_anchor=(1.55, 0.50))

    # Frame para pie
    frame_meio_pie = Frame(frame_direita,width=600, height=290,bg=co11, pady=0, relief="raised")
    frame_meio_pie.place(x=-140, y=-25)
    l_nome = Label(frame_direita, text="Para onde estão indo minhas despesas totais?", width=60, anchor=CENTER,padx=2, font=('Verdana 11 '), bg=co10, fg=co1)
    l_nome.place(x=0, y=0)
    
    canva_categoria = FigureCanvasTkAgg(figura, frame_meio_pie)
    canva_categoria.get_tk_widget().grid(row=0,column=0,padx=0)

# ---------------------- Criando frames para tabelas ----------------------------
l_nome = Label(frameBaixo, text="Quais sao minhas despesas?", width=87, anchor=NW, padx=6, font=('Verdana 11'), bg=co10, fg=co1)
l_nome.grid(row=0, column=0, columnspan=6, pady=0)

frame_tabela = Frame(frameBaixo, width=300, height=250, bg=co1)
frame_tabela.grid(row=1, column=0, pady=0)

frame_operacoes = Frame(frameBaixo, width=220, height=250, bg=co1)
frame_operacoes.grid(row=1, column=2, pady=2, padx=5)

frame_configuracao = Frame(frameBaixo, width=220, height=250, bg=co1)
frame_configuracao.grid(row=1, column=2, pady=2, padx=5)


# Função para mostrar renda

def mostrar_renda():
    # Criando componente de interface gráfica
    tabela_head = ['id','Tipo','Descrição','Total']
    lista_itens = [['1','ddd', 'ddddd', '122'], ['2','ddd', 'ddddd', '122']]

    global tree

    tree = ttk.Treeview(frame_tabela, selectmode="extended", columns=tabela_head, show="headings")
    # Vertical Scrollbar
    vsb = ttk.Scrollbar(frame_tabela, orient="vertical", command=tree.yview)
    # Horizontal Scrollbar
    hsb = ttk.Scrollbar(frame_tabela, orient="horizontal", command=tree.xview)

    tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)

    tree.grid(column=0, row=0, sticky='nsew')
    vsb.grid(column=1, row=0, sticky='ns')
    hsb.grid(column=0, row=1, sticky='ew')

    hd=["nw","nw","center","e","e"]
    h=[20,90,120,80,70]
    n=0

    for col in tabela_head:
        tree.heading(col, text=col.title(), anchor=CENTER)
        tree.column(col, width=h[n], anchor=hd[n])

        n+=1
    for item in lista_itens:
        tree.insert('', 'end', values=item)
    

    


mostrar_renda()

grafico()
Totais()
janela.mainloop()



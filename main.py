# importando do tkinter
from tkinter import *
from tkinter import ttk
import tkinter as tk

# cores

cor1 = "#1f1d1d"   # preto
cor2 = "#ebf4fa"   # branco
cor3 = "#041c40"   # azul
cor4 = "#c1cfd9"   # cinza claro
cor5 = "#ff8585"   # salmão


janela = Tk()
janela.title("Calculadora")
janela.geometry("352x355")
janela.config(bg=cor1)


# repartições

Frame_tela = Frame(janela, width=352, height=100, bg=cor2)
Frame_tela.grid(row=0, column=0)

Frame_teclado = Frame(janela, width=352, height=377, bg=cor1)
Frame_teclado.grid(row=1, column=0)


# variavel todos os valores

todos_valores = ''


# Label
valor_texto = StringVar()

app_label = Label(Frame_tela, textvariable=valor_texto, width=22,
                  height=4, padx=7, relief=FLAT, anchor="e", justify=RIGHT, font=("Ivy 18 bold"), bg=cor2, fg=cor5)
app_label.place(x=0, y=0)


# função

def entrar_valores(rola):

    global todos_valores

    todos_valores = todos_valores + str(rola)

    # Verifica a sequência "6+9"
    if todos_valores.endswith("6+9"):
        valor_texto.set("esperando '='...")  # feedback temporário
    else:
        valor_texto.set(todos_valores)

    # passando valor para tela
    valor_texto.set(todos_valores)


# expreções

def calcular():
    global todos_valores

    if todos_valores == "6+9":
        valor_texto.set("eu amo peitos")
    else:
        try:
            resultado = eval(todos_valores)
            valor_texto.set(str(resultado))
        except:
            valor_texto.set("Errou bobinho")

    todos_valores = ""


# limpar a tela para exibior o resultado
def limpar_tela():
    global todos_valores
    todos_valores = ""
    valor_texto.set("")


# botões
b_1 = Button(Frame_teclado, command=limpar_tela, text="C", width=15, height=2, bg=cor4,
             font=("Ivy 13 bold"), relief=RAISED, overrelief=RIDGE)
b_1.place(x=0, y=0)                # Limpar

b_2 = Button(Frame_teclado, command=lambda: entrar_valores('%'), text="%", width=10, height=2, bg=cor4,
             font=("Ivy 13 bold"), relief=RAISED, overrelief=RIDGE)
b_2.place(x=143, y=0)              # Porcentagem

b_3 = Button(Frame_teclado, command=lambda: entrar_valores('/'), text="÷", width=10, height=2, bg=cor5,
             fg=cor2, font=("Ivy 13 bold"), relief=RAISED, overrelief=RIDGE)
b_3.place(x=250, y=0)              # Divisão  # fileira colorida

b_4 = Button(Frame_teclado, command=lambda: entrar_valores('7'), text="7", width=8, height=2, bg=cor4,
             font=("Ivy 13 bold"), relief=RAISED, overrelief=RIDGE)
b_4.place(x=0, y=51)              # um

b_5 = Button(Frame_teclado, command=lambda: entrar_valores('8'), text="8", width=7, height=2, bg=cor4,
             font=("Ivy 13 bold"), relief=RAISED, overrelief=RIDGE)
b_5.place(x=89, y=51)              # dois

b_6 = Button(Frame_teclado, command=lambda: entrar_valores('9'), text="9", width=8, height=2, bg=cor4,
             font=("Ivy 13 bold"), relief=RAISED, overrelief=RIDGE)
b_6.place(x=168, y=51)              # três

b_7 = Button(Frame_teclado, command=lambda: entrar_valores('*'), text="x", width=10, height=2, bg=cor5,
             fg=cor2, font=("Ivy 13 bold"), relief=RAISED, overrelief=RIDGE)
b_7.place(x=250, y=51)              # multiplicação # fileira colorida

b_8 = Button(Frame_teclado, command=lambda: entrar_valores('4'), text="4", width=8, height=2, bg=cor4,
             font=("Ivy 13 bold"), relief=RAISED, overrelief=RIDGE)
b_8.place(x=0, y=102)              # quatro

b_9 = Button(Frame_teclado, command=lambda: entrar_valores('5'), text="5", width=7, height=2, bg=cor4,
             font=("Ivy 13 bold"), relief=RAISED, overrelief=RIDGE)
b_9.place(x=89, y=102)              # cinco

b_10 = Button(Frame_teclado, command=lambda: entrar_valores('6'), text="6", width=8, height=2, bg=cor4,
              font=("Ivy 13 bold"), relief=RAISED, overrelief=RIDGE)
b_10.place(x=168, y=102)              # seis

b_11 = Button(Frame_teclado, command=lambda: entrar_valores('-'), text="-", width=10, height=2, bg=cor5,
              fg=cor2, font=("Ivy 13 bold"), relief=RAISED, overrelief=RIDGE)
b_11.place(x=250, y=102)              # subtração # fileira colorida

b_12 = Button(Frame_teclado, command=lambda: entrar_valores('1'), text="1", width=8, height=2, bg=cor4,
              font=("Ivy 13 bold"), relief=RAISED, overrelief=RIDGE)
b_12.place(x=0, y=153)              # um

b_12 = Button(Frame_teclado, command=lambda: entrar_valores('2'), text="2", width=7, height=2, bg=cor4,
              font=("Ivy 13 bold"), relief=RAISED, overrelief=RIDGE)
b_12.place(x=89, y=153)              # dois

b_13 = Button(Frame_teclado, command=lambda: entrar_valores('3'), text="3", width=8, height=2, bg=cor4,
              font=("Ivy 13 bold"), relief=RAISED, overrelief=RIDGE)
b_13.place(x=168, y=153)              # três

b_14 = Button(Frame_teclado, command=lambda: entrar_valores('+'), text="+", width=10, height=2, bg=cor5,
              fg=cor2, font=("Ivy 13 bold"), relief=RAISED, overrelief=RIDGE)
b_14.place(x=250, y=153)              # soma # fileira colorida

b_1 = Button(Frame_teclado, command=lambda: entrar_valores('0'), text="0", width=15, height=2, bg=cor4,
             font=("Ivy 13 bold"), relief=RAISED, overrelief=RIDGE)
b_1.place(x=0, y=204)                # Limpar

b_2 = Button(Frame_teclado, command=lambda: entrar_valores('.'), text=".", width=10, height=2, bg=cor4,
             font=("Ivy 13 bold"), relief=RAISED, overrelief=RIDGE)
b_2.place(x=143, y=204)              # Porcentagem

b_3 = Button(Frame_teclado, command=calcular, text="=", width=10, height=2, bg=cor5,
             fg=cor2, font=("Ivy 13 bold"), relief=RAISED, overrelief=RIDGE)
b_3.place(x=250, y=204)              # Divisão  # fileira colorida


janela.mainloop()

"""
Comando	           Finalidade

Tk()	        Criar uma janela
title()	        Definir o título
geometry()	    Definir o tamanho
Label()	        Criar um texto
Button()	    Criar um botão
Entry()	        Criar um campo de entrada
pack()	        Posicionar um componente
mainloop()	    Manter a janela funcionando

"""
import tkinter as tk
from calculadora import Calculadora

class CalculadorGUI:
    def __init__(self):
        self.calc = Calculadora()

        self.janela = tk.Tk()
        self.janela.title("Calculator")
        self.janela.geometry("380x450")

        self.texto1 = tk.Label(self.janela, text="Calculadora", font = ("Arial", 22))
        self.texto1.pack()

        self.textoE1 = tk.Label(self.janela, text="Primeiro número:")
        self.textoE1.pack()

        self.entrada1 = tk.Entry(self.janela)
        self.entrada1.pack()

        self.textoE2 = tk.Label(self.janela, text="Segundo número:")
        self.textoE2.pack()

        self.entrada2 = tk.Entry(self.janela)
        self.entrada2.pack()

        self.frame = tk.Frame(self.janela)
        self.frame.pack(pady=10)
        
        botaoSomar = tk.Button(self.frame, text="+", command=lambda: self.calcular("+"))
        botaoSomar.pack(side="left",padx=5)
        
        botaoSubs = tk.Button(self.frame, text="-",command=lambda: self.calcular("-"))
        botaoSubs.pack(side="left",padx=5)
        
        botaoMulti = tk.Button(self.frame, text="x",command=lambda: self.calcular("x"))
        botaoMulti.pack(side="left",padx=5)
        
        botaoDiv = tk.Button(self.frame, text="/",command=lambda: self.calcular("/"))
        botaoDiv.pack(side="left", padx=5)
        
        self.result = tk.Label(self.janela, text="Resultado:")
        self.result.pack()

        Text_Histocio = tk.Label(self.janela, text="Histórico de cálculos", font = ("Arial", 15))
        Text_Histocio.pack()

        self.lista_historico = tk.Listbox(self.janela, width=35, height=6)
        self.lista_historico.pack()

        botao_limpar_hisotrico = tk.Button(self.janela, text="Limpar o histórico", command=lambda: self.limpar_historico())
        botao_limpar_hisotrico.pack(pady=15)

    def obter_numero(self):
        try:
            n1 = float(self.entrada1.get())
            n2 = float(self.entrada2.get())
            return n1, n2
        except ValueError:
            self.result.config(text="\nDigite números válidos")
            return None

    def calcular(self, operacao):
        numeros = self.obter_numero()

        if numeros is None:
            return

        n1, n2 = numeros

        try:
            if operacao == "+":
                resultado = self.calc.somar(n1, n2)

            elif operacao == "-":
                resultado = self.calc.subtracao(n1, n2)

            elif operacao == "x":
                resultado = self.calc.multi(n1, n2)

            elif operacao == "/":
                resultado = self.calc.divisao(n1, n2)

            self.result.config(text=f"Resultado: \n{resultado}")
        except ZeroDivisionError:
            self.result.config(text="\nNão é possível dividir por zero")

        self.atualizar_historico()

    def atualizar_historico(self):
        self.lista_historico.delete(0, tk.END)

        historico = self.calc.obter_historico()

        for text in historico:
            self.lista_historico.insert(tk.END, text)

    def limpar_historico(self):
        self.calc.limpar_historico()
        self.atualizar_historico()
       
    def executar(self):
        self.janela.mainloop()

if __name__ == "__main__":
    app = CalculadorGUI()
    app.executar()

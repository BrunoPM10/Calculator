class Calculadora:
    def __init__(self):
         self.historico = []

    def somar(self, a, b):
        resultado = a + b
        self.historico.append(f"{a} + {b} = {resultado}")
        return resultado
    
    def subtracao(self, a, b):
        resultado = a - b
        self.historico.append(f"{a} - {b} = {resultado}")
        return resultado
    
    def multi(self, a, b):
        resultado = a * b
        self.historico.append(f"{a} x {b} = {resultado}")
        return resultado
    
    def divisao(self, a, b):
        resultado = a / b
        self.historico.append(f"{a} / {b} = {resultado}")
        return resultado

    def obter_historico(self):
        return self.historico

    def limpar_historico(self):
        self.historico.clear()
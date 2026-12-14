from calculadora import Calculadora

class CalculadoraTerminal:

    def __init__(self):
        self.calc = Calculadora()

    def menu(self):
        print("====== CALCULATOR =====")
        print("1 - Soma")
        print("2 - Subtração")
        print("3 - Multiplicação")
        print("4 - Divisão")
        print("5 - Exibir histórico")
        print("6 - Limpar histórico")
        print("0 - Sair")

    def exibir_historico(self):
        historico = self.calc.obter_historico()

        if len(historico) == 0:
            print("O histórico está vazio!")

        else:
            print("===== HISTÓRICO =====")        
            for hist in historico:
                print(hist)            
            print("=====================")

    def limpar_historico(self):
        self.calc.limpar_historico()
        print("Histórico limpo com sucesso!")

    def executar(self):

        while True:

            self.menu()

            try:
                opcao = int(input("Escolha uma operação: "))
            except ValueError:
                print("Digite uma opção válida!")
                continue

            if opcao == 0:
                    print("Programa encerrado!")
                    break
            
            if 1 <= opcao <= 4:
                try:
                    n1 = float(input("O primeiro número: "))
                    n2 = float(input("O segundo número: "))
                except ValueError:
                    print("Digite números válidos!")
                    continue

                if opcao == 1:
                    print("Resultado:", self.calc.somar(n1, n2))

                elif opcao == 2:
                    print("Resultado:", self.calc.subtracao(n1, n2))

                elif opcao == 3:
                    print("Resultado:", self.calc.multi(n1, n2))

                elif opcao == 4:
                    if n2 != 0:
                        print("Resultado:", self.calc.divisao(n1, n2))
                    else:
                        print("Não é possível dividir por zero")

            elif 5 <= opcao <= 6:
                if opcao == 5:
                    self.exibir_historico()
                
                
                elif opcao == 6:
                    self.limpar_historico()
                    

            else:
                print("A opção escolhida não existe")

if __name__ == "__main__":
    calcT = CalculadoraTerminal()
    calcT.executar()

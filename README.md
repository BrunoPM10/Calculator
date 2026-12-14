# Calculator — Versão 1.0

## Descrição

Desenvolvi uma calculadora em Python 3 que permite realizar operações matemáticas, como soma, subtração, multiplicação e divisão. Esta é a primeira versão (1.0) do projeto, com funcionalidades básicas.

## Funcionalidades

- Quatro operações matemáticas básicas: soma, subtração, multiplicação e divisão
- Interface gráfica desenvolvida com Tkinter
- Interface pelo terminal
- Histórico de cálculos
- Limpeza do histórico
- Tratamento de entradas inválidas
- Tratamento da divisão por zero

## Tecnologias

- **Python 3:** linguagem de programação utilizada no desenvolvimento da calculadora
- **Tkinter:** biblioteca utilizada para criar a interface gráfica
- **unittest:** módulo utilizado para realizar testes automatizados e verificar o funcionamento das operações matemáticas e do histórico

## Estrutura do projeto

- **main.py:** responsável pela interface com o usuário pelo terminal
- **gui.py:** responsável pela interface gráfica da calculadora
- **calculadora.py:** contém a classe Calculadora, responsável pelas operações matemáticas e pelo gerenciamento do histórico de cálculos
- **test_calculadora.py:** contém os testes automatizados do projeto

## Como executar

Para executar a calculadora, abra o terminal na pasta do projeto e utilize um dos seguintes comandos:

**Pela interface de terminal:**

`python3 main.py`

**Pela interface gráfica:**

`python3 gui.py`

É necessário ter o Python 3 instalado e o Tkinter disponível para utilizar a interface gráfica.

## Testes automatizados

Os testes automatizados verificam se as funcionalidades do projeto estão funcionando corretamente.

Desenvolvi sete testes automatizados:

- Soma
- Subtração
- Multiplicação
- Divisão
- Registro do histórico de cálculos
- Limpeza do histórico
- Divisão por zero, verificando se a exceção `ZeroDivisionError` é gerada e se a operação inválida não é registrada no histórico

Para executar os testes, utilize o seguinte comando:

`python3 -m unittest -v`

## O que aprendi

Fiquei seis meses sem utilizar Python 3 e resolvi desenvolver este projeto para relembrar a linguagem. Foi uma experiência divertida e interessante.

Durante o desenvolvimento, revisei a sintaxe do Python, listas, estruturas de repetição (while e for), estruturas condicionais (if, elif e else), classes e importação de módulos.

Também aprendi a criar interfaces gráficas com Tkinter, realizar testes automatizados com unittest, tratar exceções e organizar o código utilizando programação orientada a objetos.

Esses conhecimentos foram suficientes para desenvolver uma calculadora funcional.
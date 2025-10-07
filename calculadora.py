def soma(k, n):
    return k + n

def subtracao(k, n):
    return k - n

def multiplicacao(k, n):
    return k * n

def divisao(k, n):
    if n == 0:
        return "Erro! Divisão por zero."
    return k / n

print("=== Calculadora teste py ===")
print("Operações disponíveis:")
print("1 - Soma")
print("2 - Subtração")
print("3 - Multiplicação")
print("4 - Divisão")

while True:
    escolha = input("\nEscolha uma operação (1/2/3/4) ou 'sair' para cancelar: ")

    if escolha.lower() == 'sair':
        print("Encerrando a calculadora. Até a próxima!")
        break

    if escolha not in ['1', '2', '3', '4']:
        print("Opção inválida. Tente novamente.")
        continue

    try:
        num1 = float(input("selecione o primeiro numero: "))
        num2 = float(input("selecione o segundo número: "))
    except ValueError:
        print("Por favor, digite apenas números.")
        continue

    if escolha == '1':
        print(f"Resultado: {soma(num1, num2)}")
    elif escolha == '2':
        print(f"Resultado: {subtracao(num1, num2)}")
    elif escolha == '3':
        print(f"Resultado: {multiplicacao(num1, num2)}")
    elif escolha == '4':
        print(f"Resultado: {divisao(num1, num2)}")

number1 = input("Digite um número: ")
number2 = input("Digite outro número: ")
operation = input("Digite a operação desejada (+, -, *, /): ")

if operation == "+": 
    result = float(number1) + float(number2)
elif operation == "-":
    result = float(number1) - float(number2)
elif operation == "*":
    result = float(number1) * float(number2)
elif operation == "/":
    if float(number1) !=0 and float(number2) !=0:
        result = float(number1) / float(number2)
    else:
        result = "Erro: Divisão por zero não é permitida."
else: result = "Operação invalida."

print(f"Seu resultado é {result}")
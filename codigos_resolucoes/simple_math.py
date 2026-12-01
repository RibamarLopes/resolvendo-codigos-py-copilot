#Solicitar como entrada dois números e depois vamos realizar uma operação simples entre eles
from fractions import Fraction

primeiro_numero = Fraction(input("Digite o primeiro número: "))
segundo_numero = Fraction(input("Digite o segundo número: "))
operacao = input("Escolha a operação (+, -, *, /): ").strip()

if operacao == "+":
    resultado = primeiro_numero + segundo_numero
elif operacao == "-":
    resultado = primeiro_numero - segundo_numero
elif operacao == "*":
    resultado = primeiro_numero * segundo_numero
elif operacao == "/":
    if segundo_numero == 0:
        print("Não é possível dividir por zero.")
        raise SystemExit(1)
    resultado = primeiro_numero / segundo_numero
else:
    print("Operação inválida. Escolha +, -, * ou /.")
    raise SystemExit(1)

print(f"Resultado: {resultado}")

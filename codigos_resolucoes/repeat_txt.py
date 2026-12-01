#Solicitar uma string e um número inteiro como entrada. Depois retornar a string repetida o número de vezes informado
texto = input("Digite um texto: ")
repeticoes = int(input("Digite o número de repetições: "))

print(" ".join([texto] * repeticoes))
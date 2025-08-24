#exercicio_02 unidade 5
"""Escreva um programa que calcule o fatorial de um número inteiro informado pelo usuário."""

numero = int(input("Digite um número inteiro: "))

fatorial = 1
for i in range(1, numero + 1):
    fatorial *= i
print(f"\nO fatorial de {numero} é {fatorial}")

print("-" * 20)


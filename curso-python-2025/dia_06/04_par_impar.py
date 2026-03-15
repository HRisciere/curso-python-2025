
# def par_impar(numero:int):
#     if numero % 2 == 0:
#         print("É par!")
#     else:
#         print("É ímpar!")

# numero = input("Entre com um número: ")
# numero = int(numero)

# par_impar(numero)       <<< Isso é outra maneira de fazer o de baixo!!!!


def par_impar(numero:int):
    if numero % 2 == 0:
        return "É par!"
    else:
        return "É ímpar!"

numero = input("Entre com um número: ")
numero = int(numero)

resultado = par_impar(numero)

print("O valor", numero, "é", resultado)

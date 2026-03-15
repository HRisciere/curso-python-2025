numero = input("Informe um número inteiro, para calcular a sua raiz quadrada: ")
numero = int(numero)

raiz = numero ** (1/2) ## mesma coisa que >> num ** 0.5
raiz = round(raiz, 4) ## arredonda para 4 dígitos

print("Raiz quadrada de", numero, "é:", raiz)
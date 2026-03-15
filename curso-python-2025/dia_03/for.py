# %%

nome = "Henrique Risciere"

# letra é a variável temporária e nome é onde ela vai percorrer, ou seja, a letra vai percorrer cada elemento da variável nome

for letra in nome:
    print(letra)


# %%

numero = 2
max_numero = 100

for i in range(1, max_numero+1): ## o "i" vai percorrer algumas coisa, no caso, um range, ele vai começar do numero 1 e até o último número que eu quero, 101 - 1 = 100 valores
    print(numero, "x", i, "=", numero * i)

# %%

for i in range(4, 101):
    if i % 4 == 0:
        print(i)
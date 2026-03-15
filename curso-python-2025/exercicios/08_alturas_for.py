# %%

soma = 0 # valor final
qtde_entradas = 4 # o contador de entradas

for i in range(qtde_entradas): ## Se nao colocar nada antes de qtde_entradas, ele vai considerar que vai começar do zero # range(0, qtde_entradas)
    altura = input("Entre com a altura: ")
    altura = float(altura)
    soma += altura
    qtde_entradas -= 1

print("Soma das alturas:", soma)
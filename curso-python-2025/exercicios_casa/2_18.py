
dados = {}

while True:
    frase = input("Entre com a frase: ") 
    if(frase) == "":
        break

    if frase not in dados:
        dados[frase] = 1
    else:
        dados[frase] += 1


for i, j in dados.items():
    print(i, "->", j)


# for i in dados
#   print(i, "->", dados[i])   <<<< Outra maneira de fazer

# %%
# Ordenando valores

dados = {
    "oi": 1,
    "ola": 10,
    "oi tudo bem": 3,
    "test": 2,
    "teste": 5,
}

items = list(dados.items())
items.sort(key=lambda x: x[-1], reverse=True) # forma correta, para ordenar os valores
# items.sort()   # Trocou em ordem alfabetica

for i, j in items:
    print(i, "->", j)
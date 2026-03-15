# %%
idades = [17,32,56,87]
print(idades)
idades.append(32) # Adiciona um elemento novo na lista, não criou uma lista nova e depois colocou o elemento, ela apenas adicionou o elemento
# listas são objetos mutáveis, as Strings não são mutáveis, elas são fixas
# se quiser alterar uma String, ele vai fazer uma cópia da String, fazer alteração e te devolver uma nova String
# na lista, eu estou falando do mesmo objeto, ele está sendo modificado
print(idades)

# %% Criando lista vazia

idades = []

while True:
    idade = input("Entre com a idade: ")

    if idade == "":
        break
    
    idades.append(int(idade))


print(idades)

# SHIFT + ALT + i
# HOME vai para o início da linha
# END vai para o final da linha
# CTRL + SHIFT + SETA PARA A DIREITA >> Seleciona a palavra inteira
# Se selecionar o que você quer e depois CTRL + P, digitar upper, que ele vai colocar tudo em caixa alta

media = sum(idades) / len(idades)
minimo = min(idades)
maximo = max(idades)
qtde = len(idades)

print("MEDIA", media)
print("MINIMO", minimo)
print("MAXIMO", maximo)
print("QTDE", qtde)
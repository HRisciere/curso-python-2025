# %%

x = []
for i in range(1,101):
    x.append(i)

x

# %%
# Mesma coisa do de cima 
# o "i" é o valor que vou colocar dentro da minha lista, valor por valor
# Eu vou colocar esse "i" (o primeiro), como sendo um elemento
# Então para cada vez que o "i" iterar dentro da estrutura for i in range(1,101), ele vai acabar colocando o elemento

y = [i for i in range(1,101)]
y

# %%

def eh_par(x):
    return x % 2 == 0


z = [eh_par(i) for i in range(1,101)]
z

# %%
# Só tem os números pares, por eu só estou considerando o "i" (o primeiro), se eh_par(i) for verdade

w = [i for i in range(1,101) if eh_par(i)]
w
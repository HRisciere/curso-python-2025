# %%

# Uma maneira de definir listas
# Listas no python não são arrays
# Podemos ter listas de todos os TIPOS de elementos, esses elementos NÃO PRECISAM ser do mesmo tipo
# Na lista abaixo tem vários números inteiros, mas isso não significa que é uma lista do tipo INT
# Ela está carregando elementos e por acaso esses elementos são do mesmo tipo
# Lista tem TIPO, lista é do TIPO LISTA
idades = [28, 42, 43, 35, 39, 28, 38]

print(idades)

# %%

henrique = ["Henrique", "Risciere", 27, True, "Solteiro", 0.0]

print(henrique)

type(henrique) # type devolve qual é o TIPO, como descobrir o tipo de uma determinada variável

# Acessando uma posição da lista
# Idade
print(henrique[2])

# %%

idades = [28, 42, 43, 35, 39, 28, 38]

print("Soma das idades:", sum(idades)) # Soma dos numeros da lista idades "sum"

print("qtde idades:", len(idades))

print("Média das idades:", sum(idades)/ len(idades))

print("Menor idade:", min(idades))

print("Maior idade:", max(idades))

# %%

henrique = ["Henrique Risciere", 27, 
           True, "Solteiro",
           ["estagiario", "ds jr.", "ds pl", "ds sr.", "head"],
           [1500, 4000, 4550, 6500, 10000], 
           ["Ana", "Maria", "Claudia"]]

print(len(henrique))

print(henrique[6][0])

exs = henrique[6]
primeira_ex = exs[0]
print(primeira_ex)

# %%

tamanho = len(henrique)
pos = tamanho - 1

exs = henrique[pos]

henrique[pos][len(exs)-1]

# %%

# Ao invés de ficar calculando o tamanho das coisas, a gente pode colocar apenas o "-1", isso significa que ele é o último elemento da lista

henrique[-1][-1]

# %%

# Falando sobre fatiamento
# Quero pegar apenas uma parte da lista, quero pegar os 4 primeiros elementos

henrique[0:4] # Pensar assim, 4-0, entao tenho 4 elementos, é um intervalo aberto

# %%

henrique[4][3:5]

# %%
henrique[4][-2:] ## Colocando o "-2:", significa que você quer do penúltimo até o final, também tem como colocar henrique[4][-2:5], henrique[4][-2:6]

# %%
henrique[:4]  ## Primeiros 4 elementos

# %%

# henrique[ start : stop ]  <<< na lista é assim que funciona, se ocultar o start, ele considera que você considera no início da lista e se ocultar o stop, ele vai até o final

# %%
# Imprimindo a lista de salário ao contrário

salarios = henrique[5]
# salarios[::] < assim navega de 1 em 1, é o padrão
# salarios[::2] < de dois em dois
salarios[::-1] # assim faz de trás para frente

# henrique [ start : stop : step ] < sintaxe completa para fazer o fatiamento
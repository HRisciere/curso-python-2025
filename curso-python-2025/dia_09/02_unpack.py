# %%

A = 1
B = 5

print(A)
print(B)

# %%

C = A
A = B
B = C

print(A)
print(B)

# %%
# No python eu posso fazer assim

A, B = B, A

print(A)
print(B)

# %%
# c recebe A //// d receber B
c, d = A, B

# %%
# O "B" recebe "A" e o "A" recebe o "B", porque no meio do caminho ele está criando uma tupla e agora eu estou reatribuindo
# Eu estou fazendo o unpack da TUPLA para o valor de B e o valor de A
B, A = A, B

# %%
# Aqui ele retorna PARES
dados = {"nome": "teo", "sobrenome": "calvo"}

for i, j in dados.items():
    print(i,j)

# %%

a, b = 1, 2
print(a, b)

# %%

a, b = "teo", [1,2,4]
print(a, b)

# %%

a, b, c, d = 1, 2, 3, 4
print(a,b,c,d)

# %%
# Eu imprimo as duas primeiras variáveis "a", "b" e o outros eu posso colocar em outra variável, tudo de uma vez
# Se eu quiser posso deixar "*_", ou como abaixo "*resto", sempre com o asterisco
a, b, *resto = 1,2,3,43,5454,656474,434653463,6565,4,33434,4343,3

print(a,b,resto)

# %% 
# Se eu quiser os 2 últimos

*resto, a, b = 1,2,3,43,5454,656474,434653463,6565,4,33434,4343,3
print(a,b, resto)


# %%
# Pegando o primeiro e o último
# Eu estou fazendo um *args, praticamente
a, *resto, b = 1,2,3,43,5454,656474,434653463,6565,4,33434,4343,3
print(a,b, resto)

# %%

a, *resto, b = 1,2
print(a,b, resto)

# %%

def soma(a, *args):
    total = a + sum(args)
    return total

soma(1,2,4,7)

# %%
# Fazendo o contrário
# Estou passando 4 valores de uma vez só

def soma_quatro(a,b,c,d):
    return a+b+c+d

values = [1,2,3,4]
soma_quatro(*values)

# %%
soma(*values)

# args e kwargs é apenas uma convensão
# args é não nomeado
# kwargs é porque é CHAVE e VALOR